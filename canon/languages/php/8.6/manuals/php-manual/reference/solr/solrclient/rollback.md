<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrclient/rollback.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrClient::rollback

Rollbacks all add/deletes made to the index since the last commit

# Description

    SolrUpdateResponse SolrClient::rollback()

Rollbacks all add/deletes made to the index since the last commit. It neither calls any event listeners nor creates a new searcher.

# Parameters

# Return Values

Returns a SolrUpdateResponse on success or throws a SolrClientException on failure.

# See Also

SolrClient::commit, SolrClient::optimize
