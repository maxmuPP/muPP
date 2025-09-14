class Solution:
    def minSessions(self, tasks: List[int], sessionTime: int) -> int:
        for i in range(len(tasks)-1):
            if tasks[i]>tasks[i+1]:
                x,y=i,i+1
                tasks[x],tasks[y]=tasks[y],tasks[x]
        time=0
        group=0
        while tasks!=[]:
            while time<=sessionTime:
                if not tasks:
                    break
                if time+tasks[0]<=sessionTime:
                    time+=tasks[0]
                    tasks.pop(0)
                else:
                    break
            group+=1
            time=0
        return group


