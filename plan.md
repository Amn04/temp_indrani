 
constraints: 

500 job: 

queue:


apiCall -> will do process -> add job 
				high -> process_immediatly : on exact time stamp.(0h-24h) precsion +-1min
				medium -> more tolerance on precision
				low -> more tolerance. 

resource is limited to jobs are arrange in the priority order.

loop: 
job xxxxx timestap arrived
condition:
if timestamp < 60minutes and priority high:
send queue to executer and async add to db.

priority medium:
go to db insert and push to queue

priority low: 
go to db insert and push to queue

if timestamp < 60minutes:
insert to db

loop (executer):
take create the minute queue and process the requests of that hour.
take high request first from queue
if rss left to execute pull medium queue
if rss left pull low queue

