<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrresponse/setparsemode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrResponse::setParseMode

Sets the parse mode

# Description

    bool SolrResponse::setParseMode([int $parser_mode = 0])

Sets the parse mode.

# Parameters

`parser_mode`  
SolrResponse::PARSE_SOLR_DOC parses documents in SolrDocument instances. SolrResponse::PARSE_SOLR_OBJ parses document into SolrObjects.

# Return Values
