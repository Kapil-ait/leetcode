class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        def sort(unsorted_head):
            h = unsorted_head
            if not h or not h.next:
                return h
            slow, fast = h, h.next
            while fast and fast.next:
                slow = slow.next
                fast = fast.next.next
            unsorted_l, unsorted_r = h, slow.next
            slow.next = None
            sorted_l = sort(unsorted_l)
            sorted_r = sort(unsorted_r)
            return self.merge(sorted_l, sorted_r)
        return sort(head)
    def merge(self, sorted_head_a, sorted_head_b):
        a, b = sorted_head_a, sorted_head_b
        dummy = ListNode()
        curr = dummy
        while a and b:
            if a.val < b.val:
                curr.next = a
                a = a.next
            else:
                curr.next = b
                b = b.next
            curr = curr.next
        curr.next = a if a else b
        return dummy.next
