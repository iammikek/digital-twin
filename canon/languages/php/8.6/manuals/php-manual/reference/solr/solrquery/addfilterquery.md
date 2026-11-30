<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/addfilterquery.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::addFilterQuery

Specifies a filter query

# Description

    SolrQuery SolrQuery::addFilterQuery(string $fq)

Specifies a filter query

# Parameters

`fq`  
The filter query

# Return Values

Returns the current SolrQuery object.

# Examples

<div class="example">

<div class="title">

SolrQuery::addFilterQuery example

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

$query = new SolrQuery();

$query->setQuery('*:*');

$query->addFilterQuery('color:blue,green');

$query_response = $client->query($query);

$response = $query_response->getResponse();

print_r($response['facet_counts']['facet_fields']);

?>

    
```

     &fq=color:blue,green

        

</div>
