delete:-
    write("Enter the list: "),
    read(List),

    write("Enter the element: "),
    read(Element),

    select(Element,List,NewList),

    write("New List = "),
    write(NewList),
    nl.

/*
delete.

[12,3,9].
 
9.
New List = [12,3]
true.

delete.
[23,6,3].
10.
false.

*/