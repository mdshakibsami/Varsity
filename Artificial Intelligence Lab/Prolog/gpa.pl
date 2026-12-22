gpa:-
    write("Enter total grad points: "),
    read(TotalPoints),

    write("Enter total number of courses"),
    read(TotalCourses),

    CalculateGPA is TotalPoints/TotalCourses,

    write('GPA = '),
    write(CalculateGPA),nl.


/* 
gpa.
30.
4.
*/