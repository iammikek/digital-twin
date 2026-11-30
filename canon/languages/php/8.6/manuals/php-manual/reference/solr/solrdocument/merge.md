<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdocument/merge.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDocument::merge

Merges source to the current SolrDocument

# Description

    bool SolrDocument::merge(SolrDocument $sourceDoc, [bool $overwrite = true])

Merges source to the current SolrDocument.

# Parameters

`sourceDoc`  
The source document.

`overwrite`  
If this is `true` then fields with the same name in the destination document will be overwritten.

# Return Values
