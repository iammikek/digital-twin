<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrclient/deletebyqueries.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrClient::deleteByQueries

Removes all documents matching any of the queries

# Description

    SolrUpdateResponse SolrClient::deleteByQueries(array $queries)

Removes all documents matching any of the queries

# Parameters

`queries`  
The array of queries. This must be an actual php variable.

# Return Values

Returns a SolrUpdateResponse on success and throws a SolrClientException on failure.

# Errors/Exceptions

Throws `SolrClientException` if the client had failed, or there was a connection issue.

Throws `SolrServerException` if the Solr Server had failed to process the request.

# See Also

SolrClient::deleteById, SolrClient::deleteByIds, SolrClient::deleteByQuery
