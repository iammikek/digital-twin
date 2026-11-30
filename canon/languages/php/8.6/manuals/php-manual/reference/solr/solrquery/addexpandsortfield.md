<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/addexpandsortfield.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::addExpandSortField

Orders the documents within the expanded groups (expand.sort parameter)

# Description

    SolrQuery SolrQuery::addExpandSortField(string $field, [string $order])

Orders the documents within the expanded groups (expand.sort parameter).

# Parameters

`field`  
field name

`order`  
Order ASC/DESC, utilizes SolrQuery::ORDER\_\* constants.

Default: `SolrQuery::ORDER_DESC`

# Return Values

`SolrQuery`

# See Also

SolrQuery::setExpand

SolrQuery::removeExpandSortField

SolrQuery::setExpandRows

SolrQuery::setExpandQuery

SolrQuery::addExpandFilterQuery

SolrQuery::removeExpandFilterQuery
