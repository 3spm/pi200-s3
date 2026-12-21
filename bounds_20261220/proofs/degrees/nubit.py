"""Finite checks for the no-incoming lemma in degree 80."""
import os,sys
from pathlib import Path

sys.path.insert(0,str(Path.cwd()))
from s76 import *
from cone import C
assert rows(67,0,7)=={}
assert d(66,9)==[0,0,0] and d(65,12)==[0]
assert dim(65,12)==1 and c(65,12)==[2] and tags(61,11)==[0,1]
assert basis(61,11)==['79,1,1','23,1,24,1,0'] and lin(61,11)==[('0',None,6),('1','1',3)]
assert rows(65,12,15)=={12:1,13:1,15:2}
assert op(66,9,4)==[0,0,0] and op(65,13,4)==[1] and rows(69,11,12)=={}
assert op(66,9,16)==[0,1,0] and op(65,15,16)==[0,0]
assert op(66,9,8)==[1,0,0] and op(66,10,8)==[0]
assert op(73,11,8)==[0,0] and op(73,12,8)==[0]
assert rows(80,8,16)=={9:1,10:2,11:2,13:1,15:1,16:1}
assert rows(81,0,14)=={s:1 for s in range(10,15)}
assert rows(82,0,13)=={11:1,13:1}
K=C('lz8','y.res',8)
assert K.ids[74,9]==[(0,0),(0,1),(1,1),(1,2)]
assert K.ids[73,11]==[(0,0),(0,1),(1,0)]
assert K.col(74,9,0)==K.col(74,9,1)==[]
assert [q for q,v in K.col(74,9,2)]==[(0,1)]
assert K.ids[81,11]==[(1,0),(1,1)] and K.ids[80,13]==[(0,0)] and K.col(81,11,1)==[]
assert op(80,15,1)==[0] and op(81,10,1)==[1]
assert d(74,11)==[0] and op(74,11,8)==[1]
assert K.ids[81,14]==[(0,0),(1,0),(1,1)] and K.ids[80,16]==[(0,0)]
assert all(not K.col(81,14,i) for i in range(3))
assert dim(73,15)==0 and op(73,14,8)==[0,0]
V=variables([source/'bockstein_20261214/left/r16.txt'])
assert V[82,13]=={(0,0):1} and d(82,13)==[0]
assert d(81,16)==[1] and d(81,14)==[0]
assert op(77,15,4)==[0,1,0]
print('Degree 80 obstruction check passed.')
