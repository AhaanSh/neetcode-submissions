/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */

class Solution {
public:
    ListNode* removeNthFromEnd(ListNode* head, int n) {
        ListNode dummy(0);
        dummy.next = head; 
        ListNode* curr = &dummy; 
        ListNode* prev = &dummy; 

        for (int i = 0; i < n; i++) {
            curr = curr->next;
        }

        while(curr->next) {
            curr = curr->next; 
            prev = prev->next; 
        }

        //prev = node before the one we want to delete
        ListNode* del = prev->next; 
        prev->next = del->next; 

        return dummy.next; 
    }
};
