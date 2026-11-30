<!-- Source: PHP Documentation, php/doc-en, reference/xmldiff/xmldiff-base/merge.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLDiff\Base::merge

Produce new XML document based on diff

# Description

    mixed XMLDiff\Base::merge(mixed $src, mixed $diff)

Abstract merge method to be implemented by inheriting classes.

Basically the method purpose is to produce a new XML document based on the diff information.

# Parameters

`src`  
Source XML document.

`diff`  
Document produced by the diff method.

# Return Values

Implementation dependent.
