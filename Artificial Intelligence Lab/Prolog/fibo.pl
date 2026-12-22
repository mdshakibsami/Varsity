fibo(0,0).
fibo(1,1).

fibo(N,F):-
    N>1,
    N1 is N-1,
    N2 is N-2,
    fibo(N1,F1),
    fibo(N2,F2),
    F is F1+F2.

fibonacci :-
    write("Enter the value of N: "),
    read(N),
    fibo(N,Result),
    write("Nth Fibonacci number = "),
    write(Result),
    nl.

/*
fibonacci.
 7.
*/