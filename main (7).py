class solution:
    def deletenode(self,head,x):
        if head is none and head .next is none:
            return none
        if x==1:
            return head.next
        temp=head
        cnt=1 
        while cnt<x-1 and temp.next!=none:
            temp=temp.next
            cnt+=1
        if temp.next!=none:
            temp.nrxt=temp.next.next
        return head
                    
                