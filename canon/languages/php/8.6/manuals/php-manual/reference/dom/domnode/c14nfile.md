<!-- Source: PHP Documentation, php/doc-en, reference/dom/domnode/c14nfile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMNode::C14NFile

Canonicalize nodes to a file

# Description

    int DOMNode::C14NFile(string $uri, [bool $exclusive = false], [bool $withComments = false], [array $xpath = null], [array $nsPrefixes = null])

Canonicalize nodes to a file.

# Parameters

`uri`  
Path to write the output to.

`exclusive`  
Enable exclusive parsing of only the nodes matched by the provided xpath or namespace prefixes.

`withComments`  
Retain comments in output.

`xpath`  

`nsPrefixes`  
An array of namespace prefixes to filter the nodes by.

# Return Values

Number of bytes written

# See Also

DOMNode::C14N
