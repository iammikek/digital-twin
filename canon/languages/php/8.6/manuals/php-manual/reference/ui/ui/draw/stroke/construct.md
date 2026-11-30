<!-- Source: PHP Documentation, php/doc-en, reference/ui/ui/draw/stroke/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

UI\Draw\Stroke::\_\_construct

Construct a new Stroke

# Description

public

UI\Draw\Stroke::\_\_construct

int

cap

UI\Draw\Line\Cap::Flat

int

join

UI\Draw\Line\Join::Miter

float

thickness

1

float

miterLimit

10

Shall construct a new Stroke

# Parameters

`cap`  
UI\Draw\Line\Cap::Flat, UI\Draw\Line\Cap::Round, or UI\Draw\Line\Cap::Square

`join`  
UI\Draw\Line\Join::Miter, UI\Draw\Line\Join::Round, or UI\Draw\Line\Join::Bevel

`thickness`  
The thickness of the stroke

`miterLimit`  
Miter limit (default is sensible for all supported platforms)
