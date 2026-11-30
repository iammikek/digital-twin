<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/setgroupcachepercent.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::setGroupCachePercent

Enables caching for result grouping

# Description

    SolrQuery SolrQuery::setGroupCachePercent(int $percent)

Setting this parameter to a number greater than 0 enables caching for result grouping. Result Grouping executes two searches; this option caches the second search. The server default value is 0. Testing has shown that group caching only improves search time with Boolean, wildcard, and fuzzy queries. For simple queries like term or "match all" queries, group caching degrades performance. group.cache.percent parameter

# Parameters

`percent`  

# Return Values

# Errors/Exceptions

Emits `SolrIllegalArgumentException` in case of an invalid parameter was passed.

# See Also

SolrQuery::setGroup

SolrQuery::addGroupField

SolrQuery::addGroupFunction

SolrQuery::addGroupQuery

SolrQuery::addGroupSortField

SolrQuery::setGroupFacet

SolrQuery::setGroupOffset

SolrQuery::setGroupLimit

SolrQuery::setGroupMain

SolrQuery::setGroupNGroups

SolrQuery::setGroupTruncate

SolrQuery::setGroupFormat
