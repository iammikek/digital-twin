<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrinputdocument/merge.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrInputDocument::merge

Merges one input document into another

# Description

    bool SolrInputDocument::merge(SolrInputDocument $sourceDoc, [bool $overwrite = true])

Merges one input document into another.

# Parameters

`sourceDoc`  
The source document.

`overwrite`  
If this is `true` it will replace matching fields in the destination document.

# Return Values

In the future, this will be modified to return the number of fields in the new document.
