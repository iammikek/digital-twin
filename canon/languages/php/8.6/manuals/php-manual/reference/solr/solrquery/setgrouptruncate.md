<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/setgrouptruncate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::setGroupTruncate

If true, facet counts are based on the most relevant document of each group matching the query

# Description

    SolrQuery SolrQuery::setGroupTruncate(bool $value)

If true, facet counts are based on the most relevant document of each group matching the query. The server default value is false. group.truncate parameter

# Parameters

`value`  

# Return Values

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

SolrQuery::setGroupFormat

SolrQuery::setGroupCachePercent
