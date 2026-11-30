<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrclient/deletebyquery.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrClient::deleteByQuery

Deletes all documents matching the given query

# Description

    SolrUpdateResponse SolrClient::deleteByQuery(string $query)

Deletes all documents matching the given query.

# Parameters

`query`  
The query

# Return Values

Returns a `SolrUpdateResponse` on success and throws an exception on failure.

# Errors/Exceptions

Throws `SolrClientException` if the client had failed, or there was a connection issue.

Throws `SolrServerException` if the Solr Server had failed to process the request.

# Examples

<div class="example">

<div class="title">

SolrQuery::deleteByQuery example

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

//This will erase the entire index
$client->deleteByQuery("*:*");
$client->commit();

?>

    
```

</div>

# See Also

SolrClient::deleteById, SolrClient::deleteByIds, SolrClient::deleteByQueries
