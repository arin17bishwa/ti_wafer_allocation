import time
from tc_generator_00 import   TCGenerator
from collections import Counter

def func(arr:list[int], target:int)->list[int]:
    arr.sort()
    n=len(arr)
    dp:dict[int,tuple[int,list[int]]]={0:(0,[])}

    for x in arr:
        temp_dp=dict(dp)

        for s,(cnt,subset) in dp.items():
            new_sum=s+x
            if new_sum>target:
                continue
            cand_cnt=cnt+1
            cand_subset=subset+[x]

            if new_sum not in temp_dp or (cand_cnt<temp_dp[new_sum][0]):
                temp_dp[new_sum]=(cand_cnt, cand_subset)
        dp=temp_dp

    return dp.get(target,(-1,[]))[1]


def main():
    tcg=TCGenerator()
    sample=tcg.get_sample_tc(n=1000, max_box=1000, num_elements=None)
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