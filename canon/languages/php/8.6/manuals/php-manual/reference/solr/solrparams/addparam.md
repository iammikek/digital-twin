<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrparams/addparam.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrParams::addParam

Adds a parameter to the object

# Description

    SolrParams SolrParams::addParam(string $name, string $value)

Adds a parameter to the object. This is used for parameters that can be specified multiple times.

# Parameters

`name`  
Name of parameter

`value`  
Value of parameter

# Return Values

Returns a SolrParam object on success and `false` on failure.
