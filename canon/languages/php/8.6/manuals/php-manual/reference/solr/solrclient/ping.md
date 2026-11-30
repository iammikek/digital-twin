<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrclient/ping.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrClient::ping

Checks if Solr server is still up

# Description

    SolrPingResponse SolrClient::ping()

Checks if the Solr server is still alive. Sends a HEAD request to the Apache Solr server.

# Parameters

# Return Values

Returns a `SolrPingResponse` object on success and throws an exception on failure.

# Errors/Exceptions

Throws `SolrClientException` if the client had failed, or there was a connection issue.

Throws `SolrServerException` if the Solr Server had failed to satisfy the request.

# Examples

<div class="example">

<div class="title">

SolrClient::ping example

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

$pingresponse = $client->ping();

?>

    
```

        

</div>
