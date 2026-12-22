gcd_lcm:-
    write("Enter first number: "),
    read(A),

    write("Enter second number: "),
    read(B),

    GCD is gcd(A,B),
    LCM is (A*B) // GCD,

    write("GCD = "),
    write(GCD),
    nl,

    write("LCM = "),
    write(LCM),
    nl.

/*
gcd_lcm.
12.
18.

GCD = 6
LCM = 36 

*/