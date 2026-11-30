<!-- Source: PHP Documentation, php/doc-en, faq/obtaining.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Obtaining PHP

This section has details about PHP download locations, and OS issues.

**Q:** Where can I obtain PHP?

**A:** You can download PHP from any of the members of the PHP network of sites. These can be found at <https://www.php.net/>. You can also use anonymous Git to get the absolute latest version of the source. For more information, go to <https://www.php.net/git.php>.

**Q:** Are pre-compiled binary versions available?

**A:** We only distribute precompiled binaries for Windows systems, as we are not able to compile PHP for every major Linux/Unix platform with every extension combination. Also note that many Linux distributions come with PHP built in these days. Windows binaries are available on the [Windows downloads page](https://www.php.net/downloads.php?os=windows). For Linux binaries, please visit your distribution's website.

**Q:** Where can I get libraries needed to compile some of the optional PHP extensions?

> [!NOTE]
> Those marked with a \* are to the best of our knowledge not thread safe; they are not recommended for use in a multi-threaded environment.

- [LDAP (Unix)](https://www.openldap.org/software/download/).

- [LDAP (Unix/Win)](https://wiki.mozilla.org/LDAP_C_SDK) : Mozilla Directory (LDAP) SDK

- [free LDAP server](http://www.bind9.net/download-openldap/).

- [Berkeley DB2 (Unix/Win)](http://www.sleepycat.com/) : http://www.sleepycat.com/.

- [SNMP\* (Unix)](https://www.net-snmp.org/).

- [GD (Unix/Win)](https://libgd.github.io).

- [mSQL\* (Unix)](https://hughestech.com.au/products/msql/).

- [PostgreSQL (Unix)](https://www.postgresql.org/).

- [IMAP\* (Win/Unix)](https://github.com/uw-imap/imap).

- [Sybase-CT\* (Linux, libc5)](https://www.sybase.com/) : Available locally.

- [FreeType (libttf)](https://www.freetype.org/).

- [zlib (Unix/Win32)](https://www.zlib.net/).

- [expat XML parser (Unix/Win32)](https://libexpat.github.io/).

- [PDFLib](https://www.pdflib.com/products/pdflib-family/).

- [mcrypt](https://mcrypt.sourceforge.net/).

- [mhash](https://mhash.sourceforge.net/).

- [t1lib](https://www.ibiblio.org/pub/Linux/libs/graphics/).

- [dmalloc](https://dmalloc.com/).

- [aspell](http://aspell.net/).

- [libedit](https://www.thrysoee.dk/editline/).

**Q:** How do I get these libraries to work?

**A:** You will need to follow instructions provided with the library. Some of these libraries are detected automatically when you run the 'configure' script of PHP (such as the GD library), and others you will have to enable using '`--with-EXTENSION`' options to '`configure`'. Run '`configure --help`' for a listing of these.

**Q:** I got the latest version of the PHP source code from the Git repository on my Windows machine; what do I need to compile it?

**A:** See the PHP Wiki for the latest instructions: [Step by Step Build Instructions](https://wiki.php.net/internals/windows/php-windows-builder)

**Q:** Where do I find the Browser Capabilities File?

**A:** You can find a `browscap.ini` file at <https://browscap.org/>.

**Q:** What does thread safety mean when downloading PHP?

**A:** Thread Safety means that the binary can work in a multithreaded webserver context, such as Apache 2 on Windows. Thread Safety works by creating a local storage copy in each thread, so that the data won't collide with another thread.

So what do I choose? If you choose to run PHP as a CGI binary, then you won't need thread safety, because the binary is invoked at each request. For multithreaded webservers, such as IIS5 and IIS6, you should use the threaded version of PHP.
