fact(0,1).

fact(N,F):-
    N>0,
    N1 is N-1,
    fact(N1,F1),
    F is N*F1.

factorial:-
    write("Enter a number: "),
    read(N),
    fact(N,Result),
    write("Factorial = "),
    write(Result),
    nl.

/*
factorial.
5.
*/