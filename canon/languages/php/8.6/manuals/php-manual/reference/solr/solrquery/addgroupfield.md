<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrquery/addgroupfield.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrQuery::addGroupField

Add a field to be used to group results

# Description

    SolrQuery SolrQuery::addGroupField(string $value)

The name of the field by which to group results. The field must be single-valued, and either be indexed or a field type that has a value source and works in a function query, such as ExternalFileField. It must also be a string-based field, such as StrField or TextField Uses group.field parameter

# Parameters

`value`  
The name of the field.

# Return Values

Returns an instance of `SolrQuery`.

# See Also

SolrQuery::setGroup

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

SolrQuery::setGroupCachePercent
