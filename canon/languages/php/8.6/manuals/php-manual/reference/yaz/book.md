<!-- Source: PHP Documentation, php/doc-en, reference/yaz/book.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

This extension offers a PHP interface to the YAZ toolkit that implements the [Z39.50 Protocol for Information Retrieval](https://www.loc.gov/z3950/agency/). With this extension you can easily implement a Z39.50 origin (client) that searches or scans Z39.50 targets (servers) in parallel.

The module hides most of the complexity of Z39.50 so it should be fairly easy to use. It supports persistent stateless connections very similar to those offered by the various RDB APIs that are available for PHP. This means that sessions are stateless but shared among users, thus saving the connect and initialize phase steps in most cases.

YAZ is available at <https://www.indexdata.dk/yaz/>. You can find news information, example scripts, etc. for this extension at <https://www.indexdata.dk/phpyaz/>.

> [!NOTE]
> 5.0.0.
