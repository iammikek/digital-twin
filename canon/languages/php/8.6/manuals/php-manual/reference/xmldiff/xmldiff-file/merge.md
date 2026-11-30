<!-- Source: PHP Documentation, php/doc-en, reference/xmldiff/xmldiff-file/merge.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLDiff\File::merge

Produce merged XML document

# Description

    string XMLDiff\File::merge(string $src, string $diff)

Create new XML document based on diffs and source document.

# Parameters

`src`  
Path to the source XML document.

`diff`  
Path to the XML document with the diff information.

# Return Values

String with the new XML document or NULL.
