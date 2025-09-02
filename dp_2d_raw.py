import time, json
from collections import Counter

from tc_generator_00 import TCGenerator

INF=10**9

def func(arr:list[int], target:int)->list[int]:
    n=len(arr)
    dp:list[list[int]]=[[INF]*(target+1) for _ in range(n+1)]
    parent:list=[[None]*(target+1) for _ in range(n+1)]
    dp[0][0]=0

    for i in range(1,1+n):
        x=arr[i-1]
        for s in range(target+1):
            dp[i][s]=dp[i-1][s]
            parent[i][s]=(i-1,s,False)

            if s>=x and dp[i-1][s-x]+1<dp[i][s]:
                dp[i][s]=dp[i-1][s-x]+1
                parent[i][s]=(i-1,s-x,True)

    if dp[n][target]==INF:
        return []

    ans=[]
    i,tt=n,target
    while i>0 and tt>=0:
        pi,ps,is_taken=parent[i][tt]
        if is_taken:
            ans.append(arr[i-1])
            tt=ps
        i=pi
    # print(ans)
    return ans



def main():
    tcg=TCGenerator()
    sample=tcg.get_sample_tc(n=1000, max_box=100, num_elements=None)
    print('arr:',sample['arr'])
    print('subset indices:',sample['subset'])
    print('subset:',sorted([sample['arr'][i] for i in sample['subset']]))
    print('subset size:', len(sample['subset']))
    print('target:',sample['target'])
    t1=time.perf_counter()
    ans=func(sample['arr'], sample['target'])
    t2=time.perf_counter()
    print('ans:',ans)
    print('ans size:', len(ans))
    sample_arr_counter=Counter(sample['arr'])
    ans_counter=Counter(ans)
    assert all(ans_counter[k]<=v for k,v in sample_arr_counter.items())
    assert sum(ans)==sample['target']
    assert len(ans)<=len(sample['subset'])

    print(t2-t1, 'secs')

if __name__ == '__main__':
    main()

