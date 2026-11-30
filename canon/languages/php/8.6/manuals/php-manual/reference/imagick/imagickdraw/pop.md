<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/pop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::pop

Destroys the current ImagickDraw in the stack, and returns to the previously pushed ImagickDraw

# Description

    bool ImagickDraw::pop()

Destroys the current ImagickDraw in the stack, and returns to the previously pushed ImagickDraw. Multiple ImagickDraws may exist. It is an error to attempt to pop more ImagickDraws than have been pushed, and it is proper form to pop all ImagickDraws which have been pushed.

# Return Values
