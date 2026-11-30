<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/addfacetdatefield.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::addFacetDateField

Maps to facet.date

# Description

    SolrQuery SolrQuery::addFacetDateField(string $dateField)

This method allows you to specify a field which should be treated as a facet.

It can be used multiple times with different field names to indicate multiple facet fields

# Parameters

`dateField`  
The name of the date field.

# Return Values

Returns a SolrQuery object.
