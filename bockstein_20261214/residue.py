from theory_agent.raw_certificate import *
import left_hidden as a
a.U.clear();a.vcache={} 
a.missing=600000
for key,pr in cert['proofs'].items():
 x=set()
 for q,z,i in pr:x.symmetric_difference_update(mixed(tuple(q),tuple(z))[i])
 x={i for i in x if i<HBASE}
 print(key,len(x),[name(i)for i in sorted(x)[:8]])
