## Testing the browser on every rectangle

Run from the page directory with C++17 and Node 18 or later.

~~~sh
c++ -O3 -std=c++17 -I../../../certificates/erdos-743-parity rows18.cpp -o /tmp/rows18
/tmp/rows18 | node rows18.js
~~~

The [sampler](rows18.cpp) chooses one feasible pair per rectangle using the original unrestricted embedding routine on both sides. It needs no pair bitmap. The [test](rows18.js) asks the engine embedded in [the page](eighteen.html) to try that very record first. It checks that the returned injections use the edges they claim and that the two residual trees match the request. An independent comparison roots each request at a highest-degree vertex and compares sorted parenthesis strings at all possible images of that vertex. The literal `H` shortcut checks only the first move, since the existing order-16 routine handles the rest.

The run passed one sample for every rectangle, 105,330 in `X` order and 50,127 in `Y` order. One `X` record uses the shortcut. Many records can answer the same pair. This checks browser handling of all records. The [certificate replay](complete.md) checks coverage of the full set of requests.
