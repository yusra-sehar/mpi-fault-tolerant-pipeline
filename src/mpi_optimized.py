from mpi4py import MPI
import argparse, hashlib, json, sqlite3, time
from pathlib import Path
import pandas as pd
from collections import deque
p=argparse.ArgumentParser()
p.add_argument('mode',choices=['sequential','static','dynamic','retry','replicated','ml'])
p.add_argument('csv')
p.add_argument('--trial',type=int,default=0)
p.add_argument('--batch',type=int,default=1)
p.add_argument('--tasks',type=int,default=500)
a=p.parse_args()
comm=MPI.COMM_WORLD
rank=comm.rank
size=comm.size
def work(task):
    i, rounds, risk=task
    return hashlib.pbkdf2_hmac('sha256',str(i).encode(),b'benchmark',rounds).hex()
def attempt(task, retry_enabled, attempt_no):
    if retry_enabled and task[0]%17==0 and attempt_no==0:
        return None
    return work(task)
if rank==0:
    df=pd.read_csv(a.csv).head(a.tasks)
    tasks=[(i, 1000+int(row.SCHEDULE)%20000,float(row['Gradient Boosting'])) for i,(_,row) in enumerate(df.iterrows())]
    if a.mode=='ml': tasks.sort(key=lambda t:-t[2])
else: tasks=None
comm.Barrier()
start=MPI.Wtime()
results={}
retries=0
recovery_seconds=0.0
if a.mode=='sequential':
    if rank==0: results={t[0]:work(t) for t in tasks}
elif a.mode=='static':
    chunks=[tasks[i::size] for i in range(size)] if rank==0 else None
    local=comm.scatter(chunks,root=0)
    gathered=comm.gather({t[0]:work(t) for t in local},root=0)
    if rank==0:
        for part in gathered: results.update(part)
else:
    assert size>=2
    enabled=a.mode in ('retry','replicated','ml')
    if rank==0:
        queue=deque((t,0) for t in tasks)
        pending={}
        failed_at={}
        def dispatch(w):
            # Smaller batches near the tail reduce idle time.
            k=min(a.batch,max(1,(len(queue)+size-2)//(size-1)))
            items=[queue.popleft() for _ in range(min(k,len(queue)))]
            comm.send(items,dest=w)
            if items: pending[w]=items
        for w in range(1,size): dispatch(w)
        while pending:
            status=MPI.Status()
            values=comm.recv(source=MPI.ANY_SOURCE,status=status)
            w=status.Get_source()
            for (t,n),value in zip(pending.pop(w),values):
                if value is None:
                    retries+=1
                    failed_at[t[0]]=MPI.Wtime()
                    queue.append((t,n+1))
                else:
                    results[t[0]]=value
                    if t[0] in failed_at: recovery_seconds+=MPI.Wtime()-failed_at.pop(t[0])
            dispatch(w)
    else:
        while True:
            items=comm.recv(source=0)
            if not items: break
            comm.send([attempt(t,enabled,n) for t,n in items],dest=0)
if rank==0 and a.mode in ('replicated','ml'):
    stores=[]
    for label in ['primary','replica']:
        path=Path(f'{label}_{a.mode}_{a.trial}.sqlite')
        path.unlink(missing_ok=True)
        with sqlite3.connect(path) as db:
            db.execute('CREATE TABLE results (id INTEGER PRIMARY KEY, value TEXT)')
            db.executemany('INSERT INTO results VALUES (?,?)',results.items())
        stores.append(path)
    with sqlite3.connect(stores[1]) as db:
        assert dict(db.execute('SELECT id,value FROM results'))==results
comm.Barrier()
elapsed=MPI.Wtime()-start
if rank==0:
    restore_seconds=None
    if a.mode in ('replicated','ml'):
        import shutil
        primary,replica=stores
        primary.unlink()
        restore_start=MPI.Wtime()
        shutil.copyfile(replica,primary)
        with sqlite3.connect(primary) as db:
            assert dict(db.execute('SELECT id,value FROM results'))==results
        restore_seconds=MPI.Wtime()-restore_start
    assert len(results)==len(tasks)
    digest=hashlib.sha256(json.dumps(sorted(results.items())).encode()).hexdigest()
    print(json.dumps(dict(mode=a.mode,ranks=size,trial=a.trial,seconds=elapsed,tasks=len(results),throughput=len(results)/elapsed,retries=retries,mean_retry_seconds=recovery_seconds/max(1,retries),digest=digest,batch=a.batch,restore_seconds=restore_seconds)))
