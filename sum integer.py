% sum_n(N, Sum) - Sum is the sum of integers from 1 to N

% Base case
sum_n(1, 1).

% Recursive case
sum_n(N, Sum) :-
    N > 1,
    N1 is N - 1,
    sum_n(N1, Sum1),
    Sum is N + Sum1.
