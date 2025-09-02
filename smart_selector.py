import time, json
from collections import Counter

import brute_bitmask
import dp_2d_raw
import dp_recursive_cached
import dp_iterative_hashmap
from tc_generator_00 import TCGenerator

INF=10**9

def func(arr:list[int], target:int)->list[int]:
    arr.sort(reverse=False)
    n=len(arr)
    if n<=30 or (n<=40 and target>=1e5):
        print('using bitmask')
        return brute_bitmask.func(arr,target)

    if n*target<=2e7:
        print('using raw 2d')
        return dp_2d_raw.func(arr,target)
    print('using iter hashmap')
    return dp_iterative_hashmap.func(arr, target)



def main():
    tcg=TCGenerator()
    sample=tcg.get_sample_tc(n=100, max_box=10000, num_elements=None)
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

