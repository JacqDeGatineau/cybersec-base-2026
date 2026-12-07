LINK: https://github.com/JacqDeGatineau/cybersec-base-2026

FLAW 1: Broken Access Control
https://github.com/JacqDeGatineau/cybersec-base-2026/blob/main/blog/views.py#L6 (+L16, L26, L39, L54)

The application does not require authentication to access private content. For instance by using url <root>/drafts/, one can see the list of unpublished posts. 

The problem is solvable by importing 
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
adding the decorator @login_required to post_new, post_edit and post_draft_list

FLAW 2: Cryptographic Failures
https://github.com/JacqDeGatineau/cybersec-base-2026/blob/main/blogsite/settings.py#L23

The Django SECRET_KEY is hardcoded. Password reset tokens and signed cookies are derived from this key, exposing the application to various exploits. This key is also in Git history and uploaded to a public repo, so it is permanently compromised. Debug=True aggravates things further.

Django recommended method is to load the key from the environment as well as checking the environment whether the DEBUG -variable is specifically set to True.

FLAW3: Injection
https://github.com/JacqDeGatineau/cybersec-base-2026/blob/main/blog/views.py#L68

Using the search the attacker can insert SQL-code to the search box. For instance, inputing 
' OR '1'='1 into the box return all of the posts, even those not published. The SQL -queery becomes "WHERE title LIKE '%' OR '1'='1%'".

The fix is to separate the search terms from the SQL logic by using placeholders instead of string formatting.

FLAW 4: Identification and Authentication Failures 
https://github.com/JacqDeGatineau/cybersec-base-2026/blob/main/blogsite/settings.py#L45

With standard LoginView, the attacker can attempt an unlimited number of password guesses to get in. You can just brute force your way in.

The fix is to add django.axes to the application, which is created to block simple brute-force attacks.

FLAW 5: Security Logging and Monitoring Failures
https://github.com/JacqDeGatineau/cybersec-base-2026/blob/main/blogsite/settings.py#L141

The project as it stands has no logging whatsoever. Any attempt to brute force in, publish unauthorised publish/edit and so on leve no trace whatsoever.

The fix is to configure logging for security event in settings.py and implement logging for views.py functions.
