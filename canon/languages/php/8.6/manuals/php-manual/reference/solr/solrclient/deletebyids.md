<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrclient/deletebyids.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrClient::deleteByIds

Deletes by Ids

# Description

    SolrUpdateResponse SolrClient::deleteByIds(array $ids)

Deletes a collection of documents with the specified set of ids.

# Parameters

`ids`  
An array of IDs representing the uniqueKey field declared in the schema for each document to be deleted. This must be an actual php variable.

# Return Values

Returns a `SolrUpdateResponse` on success and throws an exception on failure.

# Errors/Exceptions

Throws `SolrClientException` if the client had failed, or there was a connection issue.

Throws `SolrServerException` if the Solr Server had failed to process the request.

# See Also

SolrClient::deleteById, SolrClient::deleteByQuery, SolrClient::deleteByQueries
