<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/addfacetfield.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::addFacetField

Adds another field to the facet

# Description

    SolrQuery SolrQuery::addFacetField(string $field)

Adds another field to the facet

# Parameters

`field`  
The name of the field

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

$query = new SolrQuery();

$query->setQuery($query);

$query->addField('price')->addField('color');

$query->setFacet(true);

$query->addFacetField('price')->addFacetField('color');

$query_response = $client->query($query);

$response = $query_response->getResponse();

print_r($response['facet_counts']['facet_fields']);

?>

    
```

    SolrObject Object
    (
        [color] => SolrObject Object
            (
                [blue] => 20
                [green] => 100
            )

    )

        

</div>
