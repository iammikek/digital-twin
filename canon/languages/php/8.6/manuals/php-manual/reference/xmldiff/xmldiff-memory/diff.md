<!-- Source: PHP Documentation, php/doc-en, reference/xmldiff/xmldiff-memory/diff.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLDiff\Memory::diff

Diff two XML documents

# Description

    string XMLDiff\Memory::diff(string $from, string $to)

Diff two strings containing XML documents and produce the diff information.

# Parameters

`from`  
Source XML document.

`to`  
Target XML document.

# Return Values

String with the XML document containing the diff information or NULL.
