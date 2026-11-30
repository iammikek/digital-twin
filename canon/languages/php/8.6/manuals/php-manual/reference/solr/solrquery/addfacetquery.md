<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/addfacetquery.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::addFacetQuery

Adds a facet query

# Description

    SolrQuery SolrQuery::addFacetQuery(string $facetQuery)

Adds a facet query

# Parameters

`facetQuery`  
The facet query

# Return Values

Returns the current SolrQuery object, if the return value is used.

# Examples

<div class="example">

<div class="title">

SolrQuery::addFacetField example

</div>

```
<?php

$options = array
(
        'hostname' => SOLR_SERVER_HOSTNAME,
        'login'    => SOLR_SERVER_USERNAME,
        'password' => SOLR_SERVER_PASSWORD,
        'port'     => SOLR_SERVER_PORT,
);

$client = new SolrClient($options);

$query = new SolrQuery('*:*');

$query->setFacet(true);

$query->addFacetQuery('price:[* TO 500]')->addFacetQuery('price:[500 TO *]');

$query_response = $client->query($query);

$response = $query_response->getResponse();

print_r($response->facet_counts->facet_queries);

?>

    
```

    SolrObject Object
    (
        [price:[* TO 500]] => 14
        [price:[500 TO *]] => 2
    )


        

</div>
