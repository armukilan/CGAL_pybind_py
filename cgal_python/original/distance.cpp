#include <iostream>
#include <CGAL/Simple_cartesian.h>

typedef CGAL::Simple_cartesian<double> Kernel;
typedef Kernel::Point_2 Point;

double run_distance(double x1, double y1, double x2, double y2) {
    Point p(x1, y1), q(x2, y2);
    return CGAL::to_double(CGAL::squared_distance(p, q));
}