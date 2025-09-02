import json
import random

class TCGenerator:
    def __init__(self, seed:int=42):
        self.random=random
        self.random.seed=seed

    def get_sample_tc(self,n:int, max_box:int=10**3, num_elements:tuple[int,int]=None)->dict[str,list[int]|int]:
        if num_elements is None:
            num_elements=[1,n]
        arr:list[int]=[self.random.randint(1,max(n,max_box)) for _ in range(n)]
        subset_indices=self.random.sample(range(n), self.random.randint(min(n, num_elements[0]),min(n, num_elements[1])))
        return {
            'arr':arr,
            'subset':sorted(subset_indices),
            'target':sum(arr[i] for i in subset_indices)
        }


def main():
    obj=TCGenerator()

    ans=obj.get_sample_tc(20, max_box=30, num_elements=(3,5))

    # print(json.dumps(ans, indent=0))
    print(ans)

if __name__ == '__main__':
    main()


