con([],L,L).

con([H|T], L, [H|R]):-
    con(T,L,R).


concatenate:-
    write("Enter the first list: "),
    read(L1),

    write("Enter second list"),
    read(L2),

    con(L1,L2,Result),

    write("Concatenated List = "),
    write(Result),
    nl.


/*
concatenate.
[1,2,3].
[22,33].
*/