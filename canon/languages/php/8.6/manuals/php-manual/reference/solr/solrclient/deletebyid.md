<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrclient/deletebyid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrClient::deleteById

Delete by Id

# Description

    SolrUpdateResponse SolrClient::deleteById(string $id)

Deletes the document with the specified ID. Where ID is the value of the uniqueKey field declared in the schema

# Parameters

`id`  
The value of the uniqueKey field declared in the schema

# Return Values

Returns a `SolrUpdateResponse` on success and throws an exception on failure.

# Errors/Exceptions

Throws `SolrClientException` if the client had failed, or there was a connection issue.

Throws `SolrServerException` if the Solr Server had failed to process the request.

# See Also

SolrClient::deleteByIds, SolrClient::deleteByQuery, SolrClient::deleteByQueries
