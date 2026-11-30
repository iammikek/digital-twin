<!-- Source: PHP Documentation, php/doc-en, reference/xmldiff/xmldiff-base/diff.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLDiff\Base::diff

Produce diff of two XML documents

# Description

    mixed XMLDiff\Base::diff(mixed $from, mixed $to)

Abstract diff method to be implemented by inheriting classes.

The basic purpose of this method is to produce diff of the two documents. The param order matters and will produce different output.

# Parameters

`from`  
Source XML document.

`to`  
Target XML document.

# Return Values

Implementation dependent.
