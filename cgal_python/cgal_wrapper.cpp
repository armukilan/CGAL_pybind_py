// #include <pybind11/pybind11.h>
// #include <CGAL/Simple_cartesian.h>

// typedef CGAL::Simple_cartesian<double> Kernel;
// typedef Kernel::Point_2 Point;

// namespace py = pybind11;

// PYBIND11_MODULE(cgal_python, m) {
//     py::class_<Point>(m, "Point_2")
//         .def(py::init<double, double>())
//         .def("x", &Point::x)
//         .def("y", &Point::y);

//     m.def("squared_distance", [](const Point& p, const Point& q) {
//         return CGAL::to_double(CGAL::squared_distance(p, q));
//     }, py::arg("p"), py::arg("q"));
// }

#include <pybind11/pybind11.h>

// Declare the function from distance.cpp
double run_distance(double x1, double y1, double x2, double y2);

namespace py = pybind11;

PYBIND11_MODULE(cgal_python, m) {
    m.def("run_distance", &run_distance,
          py::arg("x1"), py::arg("y1"),
          py::arg("x2"), py::arg("y2"));
}