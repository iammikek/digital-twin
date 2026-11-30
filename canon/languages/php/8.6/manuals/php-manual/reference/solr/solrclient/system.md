<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrclient/system.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrClient::system

Retrieve Solr Server information

# Description

    void SolrClient::system()

Retrieve Solr Server information

# Parameters

# Return Values

Returns a `SolrGenericResponse` object on success.

# Errors/Exceptions

Emits `SolrClientException` if the client failed, or there was a connection issue.

Emits `SolrServerException` if the Solr Server failed to satisfy the query.
