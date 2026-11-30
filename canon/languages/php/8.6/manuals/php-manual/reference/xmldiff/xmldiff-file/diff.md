<!-- Source: PHP Documentation, php/doc-en, reference/xmldiff/xmldiff-file/diff.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XMLDiff\File::diff

Diff two XML files

# Description

    string XMLDiff\File::diff(string $from, string $to)

Diff two local XML files and produce string with the diff information.

# Parameters

`from`  
Path to the source document.

`to`  
Path to the target document.

# Return Values

String with the XML document containing the diff information or NULL.
