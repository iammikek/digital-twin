<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrutils/escapequerychars.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrUtils::escapeQueryChars

Escapes a lucene query string

# Description

    string SolrUtils::escapeQueryChars(string $str)

Lucene supports escaping special characters that are part of the query syntax.

The current list special characters are:

\+ - && \|\| ! ( ) { } \[ \] ^ " ~ \* ? : \\ /

These characters are part of the query syntax and must be escaped

# Parameters

`str`  
This is the query string to be escaped.

# Return Values

Returns the escaped string.
