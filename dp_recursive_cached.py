from collections import Counter
from functools import cache
import time
from tc_generator_00 import TCGenerator
import sys
sys.setrecursionlimit(10**9)

INF=10**9



def func(arr:list[int], target:int)->list[int]|None:
    arr.sort(reverse=True)
    n=len(arr)

    @cache
    def min_count(idx:int=0, t:int=target)->int:
        if t==0:
            return 0
        if idx==n or t<0:
            return INF
        skip=min_count(idx+1, t)

        take=1+min_count(idx+1, t-arr[idx]) if arr[idx]<=t else INF
        return min(skip,take)
        # if take is not None:
        #     take+=[arr[idx]]
        #
        # if (skip, take).count(None)==2:
        #     return None
        # elif skip is None:
        #     return take
        # elif take is None:
        #     return skip
        # else:
        #     return skip if len(skip)<len(take) else take

    min_cnt:int=min_count(0, target)
    if min_cnt>=INF:
        return None

    ans:list[int]=[]
    tt=target

    for i in range(n):
        if tt<=0:
            break
        if arr[i]<=tt and 1+min_count(i+1, tt-arr[i])==min_count(i,tt):
            tt-=arr[i]
            ans.append(arr[i])

    print(min_count.cache_info())
    return ans if tt==0 else None

    # return ans or []

def main():
    tcg=TCGenerator()
    sample=tcg.get_sample_tc(n=500, max_box=1000, num_elements=None)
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

def test_00():
    tcg=TCGenerator()
    while True:
        sample=tcg.get_sample_tc(n=10, max_box=1000, num_elements=(1,30))
        ans=func(sample['arr'], sample['target'])
        if len(sample['subset'])!=len(ans):
            break
    print(len(sample['subset']), len(ans))
    print(sample)
    print(ans)



if __name__ == '__main__':
    main()
