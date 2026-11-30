<!-- Source: PHP Documentation, php/doc-en, reference/oauth/oauthprovider/reportproblem.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OAuthProvider::reportProblem

Report a problem

# Description

    string OAuthProvider::reportProblem(string $oauthexception, [bool $send_headers = true])

Pass in a problem as an `OAuthException`, with possible problems listed in the [OAuth constants](#oauth.constants) section.

# Parameters

`oauthexception`  
The `OAuthException`.

# Return Values

# See Also

OAuthProvider::checkOAuthRequest

OAuthProvider::isRequestTokenEndpoint
