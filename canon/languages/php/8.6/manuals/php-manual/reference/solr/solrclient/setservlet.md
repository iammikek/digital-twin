<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrclient/setservlet.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrClient::setServlet

Changes the specified servlet type to a new value

# Description

    bool SolrClient::setServlet(int $type, string $value)

Changes the specified servlet type to a new value

# Parameters

`type`  
One of the following :

\- SolrClient::SEARCH_SERVLET_TYPE - SolrClient::UPDATE_SERVLET_TYPE - SolrClient::THREADS_SERVLET_TYPE - SolrClient::PING_SERVLET_TYPE - SolrClient::TERMS_SERVLET_TYPE

`value`  
The new value for the servlet

# Return Values
