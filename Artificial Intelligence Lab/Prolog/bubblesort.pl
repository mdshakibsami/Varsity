swap([X,Y|T], [Y,X|T]) :-
    X > Y.

swap([H|T], [H|T1]) :-
    swap(T,T1).

bubble_sort(List, Sorted) :-
    swap(List, NewList),
    bubble_sort(NewList, Sorted).

bubble_sort(List, List).


/*
bubble_sort([5,2,8,1], X).
*/


