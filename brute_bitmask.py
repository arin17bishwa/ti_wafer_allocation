from tc_generator_00 import TCGenerator
import time

def func(arr:list[int], target:int)->list[int]:
    n=len(arr)
    assert n<=50
    arr1:list[int]=arr[:n>>1]
    arr2:list[int]=arr[n>>1:]

    subset_sum1=half_solver(arr1)
    subset_sum2=half_solver(arr2)
    curr_min=n
    possible_bitmasks:list[int]=[]
    for k1,v1 in subset_sum1.items():
        if target-k1 in subset_sum2:
            v2=subset_sum2.get(target-k1)
            if bin(v1).count('1')+bin(v2).count('1')<curr_min:
                ans=[]
                possible_bitmasks=[v1,v2]
                curr_min=bin(v1).count('1')+bin(v2).count('1')
    ans=[]
    rebuild_subset(arr1,possible_bitmasks[0], ans)
    rebuild_subset(arr2,possible_bitmasks[1], ans)

    return ans


def rebuild_subset(arr:list[int], bitmask:int, ans:list[int]):
    n=len(arr)
    for i in range(n):
        if bitmask&(1<<i):
            ans.append(arr[i])




def half_solver(arr:list[int])->dict[int,int]:
    n=len(arr)
    subset_sums:dict[int,int]={0:0}

    for bitmask in range(1<<n):
        curr_sum=0
        for idx in range(n):
            if bitmask&(1<<idx):
                curr_sum+=arr[idx]
        subset_sums[curr_sum]=bitmask

    return subset_sums

def main():
    tcg=TCGenerator()
    sample=tcg.get_sample_tc(n=40, max_box=10, num_elements=(2,3))
    print(sample)
    t1=time.perf_counter()
    ans=func(sample['arr'], sample['target'])
    t2=time.perf_counter()
    print(ans)
    print(t2-t1, 'secs')

if __name__ == '__main__':
    main()

