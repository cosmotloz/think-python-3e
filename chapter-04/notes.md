# ==========================================================
# EXERCISE NOTES: polygon formed by isosceles triangles
# detailed explanation
# ==========================================================
Note that we want to create a polygon defined by isosceles triangles, it is helpful to mentally visualize parts of this polygon to guide your process.
You want to construct an initial isosceles triangle oriented horizontally, pointing directly to the right. To do this, turn the turtle to the right by an
angle equal to half of the apex angle of an adjacent (imaginary) triangle, let’s call this half-angle "a". Next, move forward by "r" units, this forms the
radius extending from the center to the polygon's vertex. Then, turn left by "90 + a" degrees. Since we are constructing a horizontal triangle, we need to
turn 90 degrees to the left, plus the angle "a" (compensating for the initial rightward turn). From there, move forward to construct the base. If you
imagine this isosceles triangle bisected by the line splitting its apex angle ("2a"), you can see (using the sine ratio within the resulting right-angled
triangle) that half of the base is equal to "r × sin(a)." Note, however, that the angle must be expressed in radians, as the `math` module only accepts
radians, perform this conversion directly within the sine function's argument. Finally, to obtain the full length of the base, simply multiply the result
("r × sin(a)") by two, and move forward by that distance to complete the base.  Turn the turtle to the left by "90+a", a result derived from the fact that
the sum of the interior angles of a triangle is 180°, and since the triangle is isosceles, the angles opposite the congruent sides are also equal, given
that the apex angle is "2a," the angle in question must be "90+a" (you can work out the arithmetic and geometric steps yourself). Move the turtle forward
by "r" units to complete the final side, then reorient the turtle to prepare for the next triangle by aiming it toward the triangle's own midpoint. To do
this, turn the turtle toward the opposite side (180° to the left), while subtracting the angle "a", which represents half of the apex angle, to make the
necessary adjustment (i definitely dont know if i'll continue explaining small details with so much effort).
