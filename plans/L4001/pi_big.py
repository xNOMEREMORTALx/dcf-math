import mpmath, time
t=time.time(); mpmath.mp.dps=1000060
s=mpmath.nstr(mpmath.pi,1000050,strip_zeros=False).split('.')[1][:1000000]
open('pi_1e6.txt','w').write(s)
for q in ['9697','1234','57929','13807','2701','1197','401','1231','9697']:
    print(q, s.find(q)+1)
print('time',round(time.time()-t,1))
