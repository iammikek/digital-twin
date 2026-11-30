<!-- Source: PHP Documentation, php/doc-en, chapters/intro.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# What is PHP and what can it do?

## What is PHP?

PHP (recursive acronym for *PHP: Hypertext Preprocessor*) is a widely-used open source general-purpose scripting language that is especially suited for web development and can be embedded into HTML.

Nice, but what does that mean? An example:

<div class="example">

```
<html>
    <head>
        <title>Example</title>
    </head>
    <body>

        <?php
            echo "Hi, I'm a PHP script!";
        ?>

    </body>
</html>

     
```

</div>

Instead of lots of commands to output HTML (as seen in C or Perl), PHP pages contain HTML with embedded code that does \<something\> (in this case, output `Hi, I'm a PHP script!`). The PHP code is enclosed in special [start and end processing instructions `<?php` and `?>`](#language.basic-syntax.phpmode) that allow jumping in and out of “PHP mode.”

What distinguishes PHP from something like client-side JavaScript is that the code is executed on the server, generating HTML which is then sent to the client. The client would receive the results of running that script, but would not know what the underlying code was. A web server can even be configured to process all HTML files with PHP, and then there's no way that users can tell that PHP is being used.

The best part about using PHP is that it is extremely simple for a newcomer, but offers many advanced features for a professional programmer. Don't be afraid to read the long list of PHP's features. With PHP, almost anyone can get up and running and be writing simple scripts in no time at all.

Although PHP's development is focused on server-side scripting, much more can be done with it. Read on, and see more in the [What can PHP do?](#intro-whatcando) section, or go right to the [introductory tutorial](#tutorial) to jump straight to learning about web programming.

## What can PHP do?

Anything. PHP is mainly focused on server-side scripting, so it can do anything any other CGI program can do, such as collect form data, generate dynamic page content, or send and receive cookies. But PHP can do much more.

There are two main areas where PHP scripts are used.

- Server-side scripting. This is the most widely used and main target field for PHP. Three things are needed to make this work: the PHP parser (CGI or server module), a web server, and a web browser. All these can run on a local machine in order to just experiment with PHP programming. See the [installation instructions](#install) section for more information.

- Command line scripting. A PHP script can be run without any server or browser; only the PHP parser is needed to use it this way. This type of usage is ideal for scripts regularly executed using `cron` (on Unix or macOS) or Task Scheduler (on Windows). These scripts can also be used for simple text processing tasks. See the section about [Command line usage of PHP](#features.commandline) for more information.

PHP can be [used](#install) on all major operating systems, including Linux, many Unix variants (including HP-UX, Solaris and OpenBSD), Microsoft Windows, macOS, RISC OS, and probably others. PHP also has support for most of the web servers today. This includes Apache, IIS, and many others. And this includes any web server that can utilize the FastCGI PHP binary, like lighttpd and nginx. PHP works as either a module, or as a CGI processor.

So with PHP, developers have the freedom of choosing an operating system and a web server. Furthermore, they also have the choice of using procedural programming or object-oriented programming (OOP), or a mixture of them both.

PHP is not limited to outputting HTML. PHP's abilities include outputting rich file types, such as images or PDF files, encrypting data, and sending emails. It can also easily output any text, such as JSON or XML. PHP can autogenerate these files, and save them in the filesystem, instead of printing them out, forming a server-side cache for dynamic content.

One of the strongest and most significant features in PHP is its support for a [wide range of databases](#refs.database). Writing a database-enabled web page is incredibly simple using one of the database specific extensions (e.g., for [MySQL](#book.mysqli)), or using an abstraction layer like [PDO](#book.pdo), or connect to any database supporting the Open Database Connection standard via the [ODBC](#book.uodbc) extension. Other databases may utilize [cURL](#book.curl) or [sockets](#book.sockets), like CouchDB.

PHP also has support for talking to other services using protocols such as LDAP, IMAP, SNMP, NNTP, POP3, HTTP, COM (on Windows) and countless others. It can also open raw network sockets and interact using any other protocol.

PHP has useful [text processing](#refs.basic.text) features, which include the Perl compatible regular expressions ([PCRE](#book.pcre)), and many extensions and tools to [parse and access XML documents](#refs.xml). PHP standardizes all of the XML extensions on the solid base of [libxml2](#book.libxml), and extends the feature set by adding [SimpleXML](#book.simplexml), [XMLReader](#book.xmlreader) and [XMLWriter](#book.xmlwriter) support.

And many other interesting extensions exist, which are categorized both [alphabetically](#extensions) and by [category](#funcref). And there are additional [PECL extensions](#install.pecl.intro) that may or may not be documented within the PHP manual itself, like [XDebug](https://xdebug.org/).

This page is not enough to list all the features and benefits PHP can offer. Read on in the sections about [installing PHP](#install), and see the [function reference](#funcref) part for explanation of the extensions mentioned here.
