<!-- Source: PHP Documentation, php/doc-en, reference/xmldiff/xmldiff-dom/diff.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLDiff\DOM::diff

Diff two DOMDocument objects

# Description

    DOMDocument XMLDiff\DOM::diff(DOMDocument $from, DOMDocument $to)

Diff two DOMDocument instances and produce the new one containing the diff information.

# Parameters

`from`  
Source DOMDocument object.

`to`  
Target DOMDocument object.

# Return Values

DOMDocument with the diff information or NULL.
