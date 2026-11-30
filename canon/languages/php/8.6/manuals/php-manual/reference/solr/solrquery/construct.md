<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::\_\_construct

Constructor

# Description

public

SolrQuery::\_\_construct

string

q

Constructor.

# Parameters

`q`  
Optional search query

# Return Values

None

# Errors/Exceptions

Emits `SolrIllegalArgumentException` in case of an invalid parameter was passed.

# Changelog

| Version | Description |
|----|----|
| PECL solr 2.0.0 | If `q` was invalid, then a `SolrIllegalArgumentException` is now thrown. Previously an error was emitted. |
