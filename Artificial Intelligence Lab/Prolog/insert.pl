insert:-
    write("Enter the list: "),
    read(List),

    write("Enter the element: "),
    read(Element),

    NewList = [Element | List],

    write("New List = "),
    write(NewList),
    nl.

/*
insert.
[2,3,4].
10.    

New List = [10,2,3,4]
*/