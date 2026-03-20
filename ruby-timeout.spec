%define	pkgname	timeout
Summary:	Auto-terminate potentially long-running operations in Ruby
Name:		ruby-timeout
Version:	0.4.3
Release:	1
License:	Ruby or BSD-2-Clause
Group:		Development/Languages
Source0:	https://rubygems.org/downloads/%{pkgname}-%{version}.gem
# Source0-md5:	f13acd66e9a51659127967f0e54402cf
URL:		https://github.com/ruby/timeout
BuildRequires:	rpm-rubyprov
BuildRequires:	rpmbuild(macros) >= 1.665
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Auto-terminate potentially long-running operations in Ruby.

%prep
%setup -q -n %{pkgname}-%{version}

%build
%__gem_helper spec

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT{%{ruby_vendorlibdir},%{ruby_specdir}}
cp -a lib/* $RPM_BUILD_ROOT%{ruby_vendorlibdir}
cp -p %{pkgname}-%{version}.gemspec $RPM_BUILD_ROOT%{ruby_specdir}

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.md
%{ruby_vendorlibdir}/timeout.rb
%{ruby_specdir}/%{pkgname}-%{version}.gemspec
