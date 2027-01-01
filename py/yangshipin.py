<!DOCTYPE html>
<html lang='zh-CN'>
<head>
<script>
  // 立即应用主题，避免页面闪烁 (FOUC)
  (function() {
    function getCookieTheme() {
      var match = document.cookie.match(/theme=(light|dark|system)/);
      return match ? match[1] : null;
    }
  
    function getCurrentTheme() {
      var cookieTheme = getCookieTheme();
      var savedTheme = localStorage.getItem('theme');
  
      // 优先使用 cookie 中的 theme
      if (cookieTheme) {
        // 如果 localStorage 里没有，就补回去
        if (!savedTheme) {
          localStorage.setItem('theme', cookieTheme);
        }
        return cookieTheme;
      }
  
      // 如果 cookie 中没有 theme，则使用 localStorage 中的 theme
      savedTheme = savedTheme && ['light', 'dark', 'system'].includes(savedTheme) ? savedTheme : 'system'; // 默认跟随系统
  
      return savedTheme;
    }
  
    var savedTheme = getCurrentTheme();
  
    // 检测系统是否为暗黑模式
    function isSystemDarkMode() {
      return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
    }
  
    if (savedTheme === 'system') {
      // 系统模式：移除覆盖类，让CSS媒体查询自动处理
      document.documentElement.classList.remove('dark-mode-override');
      document.documentElement.classList.remove('dark-mode');
    } else {
      // 手动模式：添加覆盖类，禁用媒体查询
      document.documentElement.classList.add('dark-mode-override');
  
      if (savedTheme === 'dark') {
        document.documentElement.classList.add('dark-mode');
      } else {
        document.documentElement.classList.remove('dark-mode');
      }
    }
  })();
</script>

<title>live/py/yangshipin.py · 362213335/01 - Gitee.com</title>
<meta content='on' http-equiv='x-dns-prefetch-control'>
<link href='//e.gitee.com' rel='dns-prefetch'>
<link href='//files.gitee.com' rel='dns-prefetch'>
<link href='//toscode.gitee.com' rel='dns-prefetch'>
<link href='https://cn-assets.gitee.com' rel='dns-prefetch'>
<link rel="shortcut icon" type="image/vnd.microsoft.icon" href="https://cn-assets.gitee.com/assets/favicon-9007bd527d8a7851c8330e783151df58.ico" />
<link rel="canonical" href="https://gitee.com/gztzdy/01" />
<meta content='gitee.com/gztzdy/01 git https://gitee.com/gztzdy/01.git' name='go-import'>
<meta charset='utf-8'>
<meta content='always' name='referrer'>
<meta content='Gitee' property='og:site_name'>
<meta content='Object' property='og:type'>
<meta content='https://gitee.com/gztzdy/01/blob/d/live/py/yangshipin.py' property='og:url'>
<meta content='https://gitee.com/static/images/logo_themecolor_circle.png' itemprop='image' property='og:image'>
<meta content='live/py/yangshipin.py · 362213335/01 - Gitee.com' itemprop='name' property='og:title'>
<meta content='自用' property='og:description'>
<meta content='码云,Gitee,代码托管,Git,Git@OSC,Gitee.com,开源,内源,项目管理,版本控制,开源代码,代码分享,项目协作,开源项目托管,免费代码托管,Git代码托管,Git托管服务' name='Keywords'>
<meta content='自用' itemprop='description' name='Description'>
<meta content='pc,mobile' name='applicable-device'>

<meta content="IE=edge" http-equiv="X-UA-Compatible" />
<meta name="csrf-param" content="authenticity_token" />
<meta name="csrf-token" content="LA9U+UHUBuFSK73G3KQzPSmbI4udFOv117+HpWnhWVxtOeuouQyxC5qEv32Qqet75ypNiWg0GRTkex/9FGZWTQ==" />

<link rel="stylesheet" media="all" href="https://cn-assets.gitee.com/assets/application-e25e1da8685a9419eebd340179eb04bf.css" />
<script>
//<![CDATA[
window.gon = {};gon.locale="zh-CN";gon.sentry_dsn=null;gon.baidu_register_hm_push=null;gon.info={"controller_path":"blob","action_name":"show","current_user":false};gon.tour_env={"current_user":null,"action_name":"show","original_url":"https://gitee.com/gztzdy/01/blob/d/live/py/yangshipin.py","controller_path":"blob"};gon.http_clone="https://gitee.com/gztzdy/01.git";gon.user_project="gztzdy/01";gon.manage_branch="管理分支";gon.manage_tag="管理标签";gon.enterprise_id=0;gon.create_reaction_path="/gztzdy/01/reactions";gon.ipipe_base_url="https://go-api.gitee.com";gon.artifact_base_url="https://go-repo.gitee.com";gon.gitee_go_remote_url="https://go.gitee.com/assets";gon.gitee_go_active=false;gon.current_project_is_mirror=false;gon.show_repo_comment=false;gon.diagram_viewer_path="https://diagram-viewer.giteeusercontent.com";gon.ent_host="e.gitee.com";gon.ref="d";
//]]>
</script>
<script src="https://cn-assets.gitee.com/assets/application-2013d82abc4fae0c635604bdcaf0b957.js"></script>
<script src="https://cn-assets.gitee.com/assets/lib/jquery.timeago.zh-CN-4a4818e98c1978d2419ab19fabcba740.js"></script>

<link rel="stylesheet" media="all" href="https://cn-assets.gitee.com/assets/projects/application-46b94c31ba11ae8c37eacce2bdb5603e.css" />
<script src="https://cn-assets.gitee.com/assets/projects/app-b782bfce33166438484201064f73a76a.js"></script>

<script type='text/x-mathjax-config'>
MathJax.Hub.Config({
  tex2jax: {
    inlineMath: [['$','$'], ['\\(','\\)']],
    displayMath: [["$$","$$"],["\\[","\\]"]],
    processEscapes: true,
    skipTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code'],
    ignoreClass: "container|files",
    processClass: "markdown-body"
  }
});
</script>
<script src="https://cn-assets.gitee.com/uploads/resources/MathJax-2.7.2/MathJax.js?config=TeX-AMS-MML_HTMLorMML"></script>

<script>
  (function () {
    var messages = {
      'zh-CN': {
        addResult: '增加 <b>{term}</b>',
        count: '已选择 {count}',
        maxSelections: '最多 {maxCount} 个选择',
        noResults: '未找到结果',
        serverError: '连接服务器时发生错误'
      },
      'zh-TW': {
        addResult: '增加 <b>{term}</b>',
        count: '已選擇 {count}',
        maxSelections: '最多 {maxCount} 個選擇',
        noResults: '未找到結果',
        serverError: '連接服務器時發生錯誤'
      }
    }
  
    if (messages[gon.locale]) {
      $.fn.dropdown.settings.message = messages[gon.locale]
    }
  }());
</script>

<script>
  var userAgent = navigator.userAgent;
  var isLessIE11 = userAgent.indexOf('compatible') > -1 && userAgent.indexOf('MSIE') > -1;
  if(isLessIE11){
    var can_access = ""
    if (can_access != "true"){
      window.location.href = "/incompatible.html";
    }
  }
  document.addEventListener("error", function (ev) {
    var elem = ev.target;
    if (elem.tagName.toLowerCase() === 'img') {
      elem.src = "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMgAAADICAAAAACIM/FCAAACh0lEQVR4Ae3ch5W0OgyG4dt/mQJ2xgQPzJoM1m3AbALrxzrf28FzsoP0HykJEEAAAUQTBBBAAAEEEEAAAQQQQAABBBBAAAEEEEAAAQQQQAABBBBAAAEEkKK0789+GK/I2ezfQB522PnS1qc8pGgXvr4tE4aY0XOUWlGImThWgyCk6DleixzE7qwBkg/MGiDPlVVAyp1VQGrPKiACDhFI6VkF5LmzCki+sg7IwDoglnVAil0IMkeG9CyUiwsxLFUVFzJJOQaKCjFCDN9RXMjIX7W6ztZXZDKKCyn8sWJvH+nca7WHDN9lROlAliPH9iRKCPI4cswFJQWxB46toLQgQ9jhn5QYZA9DOkoMUoQde5YapAxDWkoNYsOQR3KQd9CxUnIQF4S49CB9ENKlBxmDEKsFUgMCCCCAAHIrSF61f6153Ajy8nyiPr8L5MXnmm4CyT2fzN4DUvHZ+ntA2tOQBRBAAAEEEEAAAQQQ7ZBaC6TwSiDUaYHQ2yuB0MN+ft+43whyrs4rgVCjBUKTFshLC6TUAjGA3AxSaYFYLZBOC2RUAsk8h5qTg9QcbEoOsoQhQ2qQhsO5xCD5dgB5JQaZ+KBKGtKecvR81Ic0ZDjByKdDx0rSEDZ/djQbH+bkIdvfJFm98BfV8hD2zprfVdlu9PxVeyYAkciREohRAplJCaRSAplJCcQogTjSAdlyHRBvSAekJR0QRzogA+mADJkOiCPSAPEtqYBshlRAXC43hxix2QiOuEZkVERykGyNo9idIZKE0HO7XrG6OiMShlDWjstVzdPgXtUH9v0CEidAAAEEEEAAAQQQQAABBBBAAAEEEEAAAQQQQAABBBBAAAEEEEAAAQQQQP4HgjZxTpdEii0AAAAASUVORK5CYII=";
    }
  }, true);
</script>
</head>

<script src="//res.wx.qq.com/open/js/jweixin-1.2.0.js"></script>
<script>
  var title = document.title.replace(/( - Gitee| - 码云)$/, '')
      imgUrl = '';
  
  document.addEventListener('DOMContentLoaded', function(event) {
    var imgUrlEl = document.querySelector('.readme-box .markdown-body > img, .readme-box .markdown-body :not(a) > img');
    imgUrl = imgUrlEl && imgUrlEl.getAttribute('src');
  
    if (!imgUrl) {
      imgUrlEl = document.querySelector('meta[itemprop=image]');
      imgUrl = imgUrlEl && imgUrlEl.getAttribute('content');
      imgUrl = imgUrl || "https://gitee.com/static/images/logo_themecolor_circle.png";
    }
  
    wx.config({
      debug: false,
      appId: "wx74f3fbb24061d30a",
      timestamp: "1798765612",
      nonceStr: "673310050bd5cf9c6f57700364ef2f7b",
      signature: "fe874e927799f5b844333dde9df317a577697b39",
      jsApiList: [
        'onMenuShareTimeline',
        'onMenuShareAppMessage'
      ]
    });
  
    wx.ready(function () {
      wx.onMenuShareTimeline({
        title: title, // 分享标题
        link: "https://gitee.com/gztzdy/01/blob/d/live/py/yangshipin.py", // 分享链接，该链接域名或路径必须与当前页面对应的公众号JS安全域名一致
        imgUrl: imgUrl // 分享图标
      });
      wx.onMenuShareAppMessage({
        title: title, // 分享标题
        link: "https://gitee.com/gztzdy/01/blob/d/live/py/yangshipin.py", // 分享链接，该链接域名或路径必须与当前页面对应的公众号JS安全域名一致
        desc: document.querySelector('meta[name=Description]').getAttribute('content'),
        imgUrl: imgUrl // 分享图标
      });
    });
    wx.error(function(res){
      console.error('err', res)
    });
  })
</script>

<body class='blob-site-content blob_show git-project lang-zh-CN'>
<header class='common-header fixed noborder' id='git-header-nav'>
<div class='ui container'>
<div class='ui menu header-menu header-container'>
<div class='git-nav-expand-bar'>
<i class='iconfont icon-mode-table'></i>
</div>
<div class='gitee-nav__sidebar'>
<div class='gitee-nav__sidebar-container'>
<div class='gitee-nav__sidebar-top'>
<div class='gitee-nav__avatar-box'></div>
<div class='gitee-nav__buttons-box'>
<a class="ui button small fluid orange" href="/login">登录</a>
<a class="ui button small fluid basic is-register" href="/signup">注册</a>
</div>
</div>
<div class='gitee-nav__sidebar-middle'>
<div class='gitee-nav__sidebar-list'>
<ul>
<li class='gitee-nav__sidebar-item'>
<a href="/explore"><i class='iconfont icon-ic-discover'></i>
<span class='gitee-nav__sidebar-name'>开源</span>
</a></li>
<li class='gitee-nav__sidebar-item'>
<a href="/enterprises"><i class='iconfont icon-ic-enterprise'></i>
<span class='gitee-nav__sidebar-name'>企业版</span>
</a></li>
<li class='gitee-nav__sidebar-item'>
<a href="/education"><i class='iconfont icon-ic-education'></i>
<span class='gitee-nav__sidebar-name'>高校版</span>
</a></li>
<li class='gitee-nav__sidebar-item split-line'></li>
<li class='gitee-nav__sidebar-item'>
<a href="/search"><i class='iconfont icon-ic-search'></i>
<span class='gitee-nav__sidebar-name'>搜索</span>
</a></li>
<li class='gitee-nav__sidebar-item'>
<a href="/help"><i class='iconfont icon-help-circle'></i>
<span class='gitee-nav__sidebar-name'>帮助中心</span>
</a></li>
<li class='gitee-nav__sidebar-item'>
<a href="/terms"><i class='iconfont icon-file'></i>
<span class='gitee-nav__sidebar-name'>使用条款</span>
</a></li>
<li class='gitee-nav__sidebar-item'>
<a href="/about_us"><i class='iconfont icon-issuepx'></i>
<span class='gitee-nav__sidebar-name'>关于我们</span>
</a></li>
</ul>
</div>
</div>
<div class='gitee-nav__sidebar-bottom'>
<div class='gitee-nav__sidebar-close-button'>
<i class='fa fa-angle-double-left'></i>
</div>
</div>
</div>
</div>

<!-- /todo 10周年活动结束后 恢复 -->
<div class='item gitosc-logo'>
<a href="https://gitee.com"><img alt='Gitee - 基于 Git 的代码托管和研发协作平台' class='ui inline image light-mode-img' height='28' src='/static/images/logo-black.svg?t=158106664' title='Gitee - 基于 Git 的代码托管和研发协作平台' width='95'>
<img alt='Gitee - 基于 Git 的代码托管和研发协作平台' class='ui inline image dark-mode-img' height='28' src='/static/images/logo.svg?t=158106664' title='Gitee - 基于 Git 的代码托管和研发协作平台' width='95'>
</a></div>
<a title="开源" class="item " href="/explore">开源
</a><a title="企业版" class="item " href="/enterprises">企业版
</a><a title="高校版" class="item " href="/education">高校版
</a><a title="私有云" class="item" target="_blank" href="https://gitee.cn?utm_source=giteecom">私有云
</a><a title="模力方舟" class="item" id="gitee-blog" target="_blank" href="https://moark.com/serverless-api/?utm_sources=site_nav"><span>
模力方舟
</span>
<img alt='模力方舟' class='ui inline image' src='/static/images/notification-star.svg' style='transform: translate(-4.6px, -8.8px)' title='模力方舟'>
</a><a title="AI 队友" class="item" id="gitee-ai-bot" target="_blank" href="https://gitee.com/ai-teammates"><span>AI 队友</span>
</a><div class='center responsive-logo'>
<a href="https://gitee.com"><img alt='Gitee - 基于 Git 的代码托管和研发协作平台' class='ui inline image' height='24' src='/static/images/logo.svg?t=158106664' title='Gitee - 基于 Git 的代码托管和研发协作平台' width='85'>
<img alt='Gitee - 基于 Git 的代码托管和研发协作平台' class='ui inline black image' height='24' src='/static/images/logo-black.svg?t=158106664' title='Gitee - 基于 Git 的代码托管和研发协作平台' width='85'>
</a></div>
<div class='right menu userbar right-header' id='git-nav-user-bar'>
<form class="ui item" id="navbar-search-form" data-text-require="搜索关键字不能少于1个" data-text-filter="搜索格式不正确" data-text-search-site-projects="在全站搜索 %{query} 相关项目" action="/search" accept-charset="UTF-8" method="get"><input name="utf8" type="hidden" value="&#x2713;" />
<input type="hidden" name="type" id="navbar-search-type" />
<input type="hidden" name="fork_filter" id="fork_filter" value="on" />
<div class='ui search header-search' style='position: relative;'>
<input type="text" name="q" id="navbar-search-input" value="" class="prompt" placeholder="搜开源" style="width: 100%; padding-right: 32px; box-sizing: border-box;" />
<span class='iconify' data-icon='gitee:search' style='position: absolute; right: 10px; top: 50%; transform: translateY(-50%); font-size: 16px; color:rgba(0, 0, 0, 0.88); pointer-events: none;'></span>
</div>
</form>

<script>
  var can_search_in_repo = 1,
      repo = "VFhwSmVrMUVWWHBQUkVwb1RucFplbHBuUFQxaE56WXpaZz09YTc2M2Y=",
      reponame = "gztzdy/01";
  
  $(function() {
    var $search = $('#navbar-search-form .ui.search');
    var $form = $('#navbar-search-form');
    var searchSiteProjectsText = $form.data('text-search-site-projects');
  
    $form.on('submit', function(e) {
      e.preventDefault(); // 防止默认提交
      var query = $('#navbar-search-input').val();
      if (query) {
        window.location = '/search?fork_filter=on&q=' + encodeURIComponent(query);
      }
    });
  
    // 原有的搜索逻辑保持不变
    $search.search({
      apiSettings: {
        url: '/search/relative_project?q=' + encodeURIComponent('{query}'),
        onResponse: function (res) {
          if (res && res.status === 200 && res.data) {
            var query = htmlSafe($search.search('get value'));
  
            res.data.map(function (item) {
              item.path_ns = '/' + item.path_ns;
              item.icon = 'iconfont icon-project-public';
            });
            res.data.unshift({
              name_ns: searchSiteProjectsText.replace('%{query}', "<b class='hl'>" + query + "</b>"),
              path_ns: '/search?fork_filter=on&q=' + encodeURIComponent(query),
              icon: 'iconfont icon-search'
            });
            return res;
          } else {
            return { data: [] };
          }
        }
      },
      fields: {
        results: 'data',
        description: 'name_ns',
        url: 'path_ns',
      },
      minCharacters: 1,
      maxResults: 10,
      searchDelay: 250,
      showNoResults: false,
      transition: 'fade'
    });
  });
</script>

<script src="https://cn-assets.gitee.com/webpacks/gitee_icons-db24f196ed7cfb3a6136.bundle.js"></script>
<script src="https://cn-assets.gitee.com/assets/theme_toggle-0c8215e3e0cd891c42ea4226ae882bfb.js"></script>
<link rel="stylesheet" media="screen" href="https://cn-assets.gitee.com/assets/fonts/font-awesome-febf886370cf750ab95af17cede1d51f.css" />
<a class="item git-nav-user__login-item" href="/login">登录
</a><a class="item git-nav-user__register-item" href="/signup">注册
</a><script>
  $('.destroy-user-session').on('click', function() {
    localStorage.setItem('theme', 'system');
    $.cookie('access_token', null, { path: '/' });
  })
</script>

</div>
</div>
</div>
</header>
<script>
  Gitee.initNavbar()
  Gitee.initRepoRemoteWay()
  $.cookie('user_locale',null)
</script>

<script>
  var userAgent = navigator.userAgent;
  var isLessIE11 = userAgent.indexOf('compatible') > -1 && userAgent.indexOf('MSIE') > -1;
  if(isLessIE11){
    var can_access = ""
    if (can_access != "true"){
      window.location.href = "/incompatible.html";
    }
  }
</script>

<div class='fixed-notice-infos'>
<div class='all-messages'>
</div>
<div class='ui container'>
<div class='flash-messages' id='messages-container'></div>
</div>
<script>
  (function() {
    $(function() {
      var $error_box, alertTip, notify_content, notify_options, template;
      template = '<div data-notify="container" class="ui {0} message" role="alert">' + '<i data-notify="dismiss" class="close icon"></i>' + '<span data-notify="message">{2}</span>' + '</div>';
      notify_content = null;
      notify_options = {};
      alertTip = '';
      $error_box = $(".flash_error.flash_error_box");
      if (notify_options.type === 'error' && $error_box.length > 0 && !$.isEmptyObject(notify_content.message)) {
        if (notify_content.message === 'captcha_fail') {
          alertTip = "验证码不正确";
        } else if (notify_content.message === 'captcha_expired') {
          alertTip = "验证码已过期，请点击刷新";
        } else if (notify_content.message === 'not_found_in_database') {
          alertTip = "帐号或者密码错误";
        } else if (notify_content.message === 'not_found_and_show_captcha') {
          alertTip = "帐号或者密码错误";
        } else if (notify_content.message === 'phone_captcha_fail') {
          alertTip = "手机验证码不通过";
        } else {
          alertTip = notify_content.message;
        }
        return $error_box.html(alertTip).show();
      } else if (notify_content) {
        if ("show" === 'third_party_binding') {
          return $('#third_party_binding-message').html(notify_content.message).addClass('ui message red');
        }
        notify_options.delay = 3000;
        notify_options.template = template;
        notify_options.offset = {
          x: 10,
          y: 30
        };
        notify_options.element = '#messages-container';
        return $.notify(notify_content, notify_options);
      }
    });
  
  }).call(this);
</script>

</div>
<script>
  (function() {
    $(function() {
      var setCookie;
      setCookie = function(name, value) {
        $.cookie(name, value, {
          path: '/',
          expires: 365
        });
      };
      $('#remove-bulletin, #remove-bulletin-dashboard').on('click', function() {
        setCookie('remove_bulletin', "gitee-maintain-1798701426");
        $('#git-bulletin').hide();
      });
      $('#remove-member-bulletin').on('click', function() {
        setCookie('remove_member_bulletin', "gitee_member_bulletin");
        $(this).parent().hide();
      });
      return $('#remove-gift-bulletin').on('click', function() {
        setCookie('remove_gift_bulletin', "gitee-gift-bulletin");
        $(this).parent().hide();
      });
    });
  
  }).call(this);
</script>
<script>
  function closeMessageBanner(pthis, type, val) {
    var json = {}
  
    val = typeof val === 'undefined' ? null : val
    $(pthis).parent().remove()
    if (type === 'out_of_enterprise_member') {
      json = {type: type, data: val}
    } else if (type === 'enterprise_overdue') {
      json = {type: type, data: val}
    }
    $.post('/profile/close_flash_tip', json)
  }
</script>

<div class='project_detail site-content'>
<div class='git-project-header'>
<div class='fixed-notice-infos'>
<div class='ui info icon floating message green' id='fetch-ok' style='display: none'>
<div class='content'>
<div class='header status-title'>
<i class='info icon status-icon'></i>
代码拉取完成，页面将自动刷新
</div>
</div>
</div>
<div class='ui info icon floating message error' id='fetch-error' style='display: none'>
<div class='content'>
<div class='header status-title'>
<i class='info icon status-icon'></i>
<span class='error_msg'></span>
</div>
</div>
</div>
</div>
<div class='ui container'>

<div class='git-project-header-details'>
<div class='git-project-header-container'>
<div class='git-project-header-actions'>
<div class='tootip no-arrow' data-position='bottom center' data-tooltip='试试让马建仓 AI 助手来解读仓库吧～'>
<div class='chat-button'>
<a target="_blank" class="d-align-center" href="https://chat.gitee.com?repo_owner=gztzdy&amp;repo_path=01"><img alt="richgiteeai" style="width:14px; height:14px;" src="https://cn-assets.gitee.com/assets/rich_giteeai-78477b2d4703c69031f90ac6a524c3e3.svg" />
</a></div>
</div>
<span class='ui buttons basic watch-container'>
<div class='ui dropdown button js-project-watch' data-watch-type='unwatch'>
<input type='hidden' value=''>
<i class='iconfont icon-watch'></i>
<div class='text'>
Watch
</div>
<i class='dropdown icon'></i>
<div class='menu'>
<a data-value="unwatch" class="item" rel="nofollow" data-method="post" href="/gztzdy/01/unwatch"><i class='iconfont icon-msg-read'></i>
不关注
</a><a data-value="watching" class="item" rel="nofollow" data-method="post" href="/gztzdy/01/watch"><i class='iconfont icon-msg-read'></i>
关注所有动态
</a><a data-value="releases_only" class="disabled item" rel="nofollow" data-method="post" href="/gztzdy/01/release_only_watch"><i class='iconfont icon-msg-read'></i>
仅关注版本发行动态
</a><a data-value="ignoring" class="item" rel="nofollow" data-method="post" href="/gztzdy/01/ignoring_watch"><i class='iconfont icon-msg-read'></i>
关注但不提醒动态
</a></div>
</div>
<style>
  .js-project-watch .text .iconfont {
    display: none; }
  .js-project-watch a, .js-project-watch a:hover {
    color: #000; }
  .js-project-watch .item > .iconfont {
    visibility: hidden;
    margin-left: -10px; }
  .js-project-watch .selected .iconfont {
    visibility: visible; }
  .js-project-watch .menu {
    margin-top: 4px !important; }
</style>
<script>
  $('.js-project-watch').dropdown({
    action: 'select',
    onChange: function(value, text, $selectedItem) {
      var type = value === 'unwatch' ? 'Watch' : 'Watching';
      $(this).children('.text').text(type);
      $(this).dropdown('set selected', value)
    }
  });
</script>

<a class="ui button action-social-count" title="1" href="/gztzdy/01/watchers">1
</a></span>
<span class='basic buttons star-container ui'>
<a class="ui button star" href="/login"><i class='iconfont icon-star'></i>
Star
</a><a class="ui button action-social-count " title="0" href="/gztzdy/01/stargazers">0
</a></span>
<span class='ui basic buttons fork-container' title='无权 Fork 此仓库'>
<a class="ui button fork" title="你必须登录后才可以fork一个仓库" href="/login"><i class='iconfont icon-fork'></i>
Fork
</a><a class="ui button action-social-count disabled-style" title="0" href="/gztzdy/01/members">0
</a></span>
</div>
<h2 class='git-project-title mt-0 mb-0'>
<span class="project-title"><i class="project-icon iconfont icon-project-public" style='margin-right: 4px' title="这是一个公开仓库"></i> <a title="362213335" class="author" href="/gztzdy">362213335</a> / <a title="01" class="repository" target="" style="padding-bottom: 0px; margin-right: 4px" href="/gztzdy/01">01</a></span><span class="project-badges"><style>
  .gitee-modal {
    width: 500px !important; }
</style>
</span>
<input type="hidden" name="project_title" id="project_title" value="362213335/01" />
</h2>
</div>
</div>
</div>
<script>
  var title_import_url = "false";
  var title_post_url = "/gztzdy/01/update_import";
  var title_fork_url = "/gztzdy/01/sync_fork";
  var title_project_path = "01";
  var title_p_name = "01";
  var title_p_id= "32305382";
  var title_description = "自用";
  var title_form_authenticity_token = "FaSEt3HOSUxROVtBNsPg80auptApy/l6llVOmHqKm6BUkjvmiRb+ppmWWfp6zji1iB/I0tzrC5ulkdbABw2UsQ==";
  var watch_type = "unwatch";
  var checkFirst = false;
  
  $('.js-project-watch').dropdown('set selected', watch_type);
  $('.checkbox.sync-wiki').checkbox();
  $('.checkbox.sync-prune').checkbox();
  $('.checkbox.team-member-checkbox').checkbox();
  $('.project-closed-label').popup({ 
    popup: '.project-closed-popup', 
    position: 'top center', 
    hoverable: true,
  });
</script>
<style>
  i.loading, .icon-sync.loading {
    -webkit-animation: icon-loading 1.2s linear infinite;
    animation: icon-loading 1.2s linear infinite;
  }
  .qrcode_cs {
    float: left;
  }
  .check-sync-wiki {
    float: left;
    height: 28px;
    line-height: 28px;
  }
  .sync-wiki-warn {
    color: #e28560;
  }
</style>

<div class='git-project-nav'>
<div class='ui container'>
<div class='ui secondary pointing menu'>
<a class="item active " href="/gztzdy/01"><i class='iconfont icon-code'></i>
代码
</a><a class="item " href="/gztzdy/01/issues"><i class='iconfont icon-task'></i>
Issues
<span class='ui mini circular label'>
0
</span>
</a><a class="item " href="/gztzdy/01/pulls"><i class='iconfont icon-pull-request'></i>
Pull Requests
<span class='ui mini circular label'>
0
</span>
</a><a class="item " href="/gztzdy/01/wikis"><i class='iconfont icon-wiki'></i>
Wiki
</a><a class="item  " href="/gztzdy/01/graph/d"><i class='iconfont icon-statistics'></i>
统计
</a><a class="item " href="/gztzdy/01/gitee_go"><i class='iconfont icon-workflow'></i>
流水线
</a><div class='item'>
<div class='ui pointing top right dropdown git-project-service'>
<div>
<i class='iconfont icon-service'></i>
服务
<i class='dropdown icon'></i>
</div>
<div class='menu' style='display:none'>
<a class="item" href="/gztzdy/01/javadoc"><img src="https://cn-assets.gitee.com/assets/maven-bd58aee84f266d64d4b8ce5b006a9fcf.png" alt="Maven" />
<div class='item-title'>
JavaDoc
</div>
</a><a class="item" href="/gztzdy/01/phpdoc"><img src="https://cn-assets.gitee.com/assets/phpdoc-a99f87c2feaa2fd99e5065377a39487e.png" alt="Phpdoc" />
<div class='item-title'>
PHPDoc
</div>
</a><a class="item" target="_blank" href="https://gitee.com/help/articles/4193"><img src="https://cn-assets.gitee.com/assets/jenkins_for_gitee-554ec65c490d0f1f18de632c48acc4e7.png" alt="Jenkins for gitee" />
<div class='item-title'>
Jenkins for Gitee
</div>
</a><a class="item" target="_blank" href="https://gitee.com/help/articles/4318"><img src="https://cn-assets.gitee.com/assets/cloudbase-1197b95ea3398aff1df7fe17c65a6d42.png?20200925" alt="Cloudbase" />
<div class='item-title'>
腾讯云托管
</div>
</a><a class="item" target="_blank" href="https://gitee.com/help/articles/4330"><img src="https://cn-assets.gitee.com/assets/cloud_serverless-686cf926ced5d6d2f1d6e606d270b81e.png" alt="Cloud serverless" />
<div class='item-title'>
腾讯云 Serverless
</div>
</a><a class="item" href="/gztzdy/01/open_sca"><img src="https://cn-assets.gitee.com/assets/open_sca/logo-9049ced662b2f9936b8001e6f9cc4952.png" alt="Logo" />
<div class='item-title'>
悬镜安全
</div>
</a><a class="item" target="_blank" href="https://help.gitee.com/devops/connect/Aliyun-SAE"><img src="https://cn-assets.gitee.com/assets/SAE-f3aa9366a1e2b7fff4747402eb8f10c3.png" alt="Sae" />
<div class='item-title'>
阿里云 SAE
</div>
</a><a class="item" id="update-codeblitz-link" target="_blank" href="https://gitee.com/link?target=https%3A%2F%2Fcodeblitz.cloud.alipay.com%2Fgitee%2Fgztzdy%2F01%2Ftree%2Fd%2Flive%2Fpy%2Fyangshipin.py"><img style="width:100px;margin-top:4px" src="https://cn-assets.gitee.com/assets/Codeblitz-8824e38875a106e16e29ff57ec977b08.png" alt="Codeblitz" />
<div class='item-title'>
Codeblitz
</div>
</a><a class="item" id="update-codeblitz-link" target="_blank" href="/gztzdy/01/sbom"><img style="width:30px;margin-top:4px" src="https://cn-assets.gitee.com/assets/SBOM-36dbd3141411c5c1e9095e8d1d21baf0.png" alt="Sbom" />
<div class='item-title'>
SBOM
</div>
</a><a class="item" href="/gztzdy/01/qilin_profile"><img class="qilin-profile-nav-logo" src="https://cn-assets.gitee.com/assets/qilin_profile-a1a9c6fee979fdf21e79f25c1f1c18b2.png" alt="Qilin profile" />
<div class='item-title'>
开发画像分析
</div>
</a><button class='ui orange basic button quit-button' id='quiting-button'>
我知道了，不再自动展开
</button>
</div>
</div>
</div>
</div>
</div>
</div>
<script>
  $('.git-project-nav .ui.dropdown').dropdown({ action: 'nothing' });
  $('.git-project-service').dropdown({
    on: 'click',
    action: 'nothing',
    onShow: function () {
      const branch = 'd'
      let newUrl = `https://codeblitz.cloud.alipay.com/gitee/gztzdy/01/tree/`
      const url = decodeURIComponent(window.location.pathname);
      const startIndex = url.indexOf('d');
      if (startIndex !== -1) {
        newUrl = newUrl + url.substring(startIndex); // 从分支名开始截取
      }else{
        newUrl = newUrl + branch
      }
      const linkElement = document.getElementById("update-codeblitz-link");
      linkElement.setAttribute("href", window.location.origin + "/link?target=" + encodeURIComponent(newUrl));
    },
  })
</script>
<style>
  .git-project-nav i.checkmark.icon {
    color: green;
  }
  #quiting-button {
    display: none;
  }
  
  .git-project-nav .dropdown .menu.hidden:after {
    visibility: hidden !important;
  }
</style>
<script>
  isSignIn = false
  isClickGuide = false
  $('#git-versions.dropdown').dropdown();
  $.ajax({
    url:"/gztzdy/01/access/add_access_log",
    type:"GET"
  });
  $('#quiting-button').on('click',function() {
    $('.git-project-service').click();
    if (isSignIn) {
      $.post("/projects/set_service_guide")
    }
    $.cookie("Serve_State", true, { expires: 3650, path: '/'})
    $('#quiting-button').hide();
  });
  if (!(isClickGuide || $.cookie("Serve_State") == 'true')) {
    $('.git-project-service').click()
    $('#quiting-button').show()
  }
</script>

</div>
<div class='ui container'>
<div class='register-guide'>
<div class='register-container'>
<div class='regist'>
加入 Gitee
</div>
<div class='description'>
与超过 1400万 开发者一起发现、参与优秀开源项目，私有仓库也完全免费 ：）
</div>
<a class="ui orange button free-registion" href="/signup?from=project-guide">免费加入</a>
<div class='login'>
已有帐号？
<a href="/login?from=project-guide">立即登录</a>
</div>
</div>
</div>

<script defer='defer' src='/static/javascripts/file-icons.js'></script>
<div class='git-project-content-wrapper'>

<div class='ui grid blob-ddd' id='project-wrapper'>
<div class='project-left-side-contaner wide column left-side' id='project-left-side-contaner'>
<link href='/webpacks/osc-element-ui-theme/index.css' rel='stylesheet' type='text/css'>
<div class='left-side-container' style='height: 100%'>
<div class='d-flex-between'>
<div class='d-align-center' id='left-head_root_file'>
<div class='file-iconify-item' onclick="$('.project-left-side-contaner').hide();$('#file-iconify-wrapper').removeClass('hide').addClass('d-align-center')">
<span class='iconify' data-icon='gitee:sidebar-expand' style='font-size: 16px;'></span>
</div>
<span class='text-bold'>文件</span>
</div>
<div class='ml-1' id='left-head_root_actions' style='flex: 1'>
<div class='ui horizontal list repo-action-list d-flex d-align-center repo-action-list-right'>
<div class='item search-box-container'>
<div class='ui icon input search-input' id='search-box'>
<input class='search-file-name' maxlength='40' placeholder='搜索文件' type='text'>
</div>
<a class='d-flex d-align-center head-search-file-btn' id='search-file-btn'>
<span class='iconify' data-icon='gitee:search' style='font-size: 16px;color:#979CAC;margin-right:10px'></span>
</a>
<div class='filter-file-container' style='display: none;'></div>
</div>
<script>
  (function() {
    const $dropdown = $('#git-tree-file[data-id="project_tree"]');
    const dropdownEl = $dropdown[0];
    const $plusBox = $dropdown.closest('.plus-box');
    const dropdownAppendToBody = false;
    let allowHide = true;
  
    if (dropdownAppendToBody) {
      document.body.addEventListener('click', function(e) {
        allowHide = true;
        let current = e.target;
        while (current !== null) {
          if (current === dropdownEl) {
            allowHide = false;
            break;
          }
          current = current.parentElement;
        }
        if (allowHide) $dropdown.dropdown('hide');
      }, true);
    }
  
    $dropdown.dropdown({
      action: 'hide',
      onHide: function () {
        $plusBox.removeClass('click-active');
  
        return allowHide;
      },
      onShow: function () {
        $plusBox.addClass('click-active');
  
        if (!dropdownAppendToBody) return;
        const $wrapper = this.$menuWrapper || $('<div class="ui top dropdown active visible"></div>');
        const offset = $(this).offset();
        $wrapper.css({
          position: 'absolute',
          top: offset.top,
          left: offset.left,
          marginTop: '1rem',
          zIndex: 1000
        });
  
        if (this.loaded) return;
  
        // destroy prev dropdown
        document.querySelectorAll('.ui.dropdown[data-prev-dropdown]').forEach(function(el) {
          el.parentNode.removeChild(el);
        });
        const $menu = $(this).find('.menu');
        $menu.css({
          display: 'block',
          border: '1px solid rgba(34,36,38,0.15)',
          borderRadius: '4px',
          boxShadow: '0px 2px 3px 0px rgba(34, 36, 38, 0.15)'
        });
        // 移动到 body
        $wrapper.append($menu);
        $wrapper.appendTo('body');
        $wrapper.attr('data-prev-dropdown', '');
        this.$menuWrapper = $wrapper;
        this.loaded = true;
      }
    });
  })();
  
  $('#git-project-root-actions #git-tree-file').on('click', function() {
    $('#git-project-root-actions .plus-box').addClass('click-active')
    $('#git-project-root-actions .repo-dropdown-box').addClass('transition visible')
  })
  
  $('.disabled-upload-readonly').popup({
    content: "只读目录不允许上传文件",
    className: {
      popup: 'ui popup',
    },
    position: 'bottom center',
  })
  $('.disabled-create-folder').popup({
    content: "只读目录不允许创建目录",
    className: {
      popup: 'ui popup',
    },
    position: 'bottom center',
  })
  $('.disabled-create-file').popup({
    content: "只读目录不允许创建文件",
    className: {
      popup: 'ui popup',
    },
    position: 'bottom center',
  })
  $('.disabled-create-submodule').popup({
    content: "只读目录不允许创建子模块",
    className: {
      popup: 'ui popup',
    },
    position: 'bottom center',
  })
  $('.disabled-upload-readonly, .disabled-create-folder, .disabled-create-file, .disabled-create-submodule').click(function() {
    return false
  })
</script>
<style>
  .disabled-upload-readonly, .disabled-create-file, .disabled-create-folder, .disabled-create-submodule {
    background-color: #dcddde !important;
    color: rgba(0, 0, 0, 0.4) !important;
    opacity: 0.3 !important;
    background-image: none !important;
    -webkit-box-shadow: none !important;
            box-shadow: none !important; }
</style>

<div class='item compare-box' data-content='对比视图'>
<a class="ui d-flex d-align-center webide" target="_blank" href="/gztzdy/01/compare/d...d"><span class='iconify' data-icon='gitee:diff' style='font-size: 16px;color:#979CAC;margin-right:12px'></span>
</a></div>
</div>
<script>
  $('.webIDE-box').popup()
  $('.compare-box').popup()
</script>
<script src="https://cn-assets.gitee.com/assets/file_search/app-21e8df8af6aa09b8995390509269205b.js"></script>
<style>
  .filter-file-container-hide {
    display: none !important; }
</style>

</div>
</div>
<div class='left-project-branch-item git-project-branch-item'>
<input type="hidden" name="path" id="path" value="live/py/yangshipin.py" />
<div class='ui top left pointing dropdown gradient button dropdown-has-tabs' id='git-project-branch'>
<input type="hidden" name="ref" id="ref" value="d" />
<div class='default text'>
d
</div>
<i class='dropdown icon'></i>
<div class='menu'>
<div class='ui left icon input'>
<span class='dropdown-search-icon iconify' data-icon='gitee:search' style='font-size: 14px;'></span>
<input class='search-branch' placeholder='搜索分支' type='text'>
</div>
<div class='tab-menu project-branch-tab-menu d-flex'>
<div class='tab-menu-item' data-placeholder='搜索分支' data-tab='branches'>
分支 (8)
</div>
<div class='d-align-center' style='flex:1;justify-content:end;'>
<div class='tab-menu-action' data-tab='branches'>
<a class="ui link button" href="/gztzdy/01/branches">管理</a>
</div>
<div class='tab-menu-action' data-tab='tags'>
<a class="ui link button" href="/gztzdy/01/tags">管理</a>
</div>
</div>
</div>
<div class='tab scrolling menu' data-tab='branches' id='branches_panel'>
<div data-value="d" class="item" title="d"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>d</span></div>
<div data-value="k" class="item" title="k"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>k</span></div>
<div data-value="h" class="item" title="h"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>h</span></div>
<div data-value="e" class="item" title="e"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>e</span></div>
<div data-value="gz" class="item" title="gz"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>gz</span></div>
<div data-value="iptvgz" class="item" title="iptvgz"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>iptvgz</span></div>
<div data-value="lkh" class="item" title="lkh"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>lkh</span></div>
<div data-value="logo" class="item" title="logo"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>logo</span></div>
</div>
</div>
</div>
<style>
  .iconfont.icon-shieldlock {
    color: #8c92a4;
  }
  .dropdown-search-icon {
    position: absolute;
    top: 8px;
    left: 11px;
  }
</style>
<style>
  #git-project-branch .project-branch-tab-menu, .project-branch-item .project-branch-tab-menu {
    padding-left: 0px !important;
    padding-right: 0px !important;
    margin: 0 11px !important;
    border-bottom: 1px solid #dfe3e9 !important; }
  #git-project-branch .ui.dropdown .menu, .project-branch-item .ui.dropdown .menu {
    width: 360px !important; }
    #git-project-branch .ui.dropdown .menu .item, .project-branch-item .ui.dropdown .menu .item {
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap; }
  #git-project-branch .tab-menu-actions, .project-branch-item .tab-menu-actions {
    position: absolute;
    right: 0px !important;
    bottom: 0.357em; }
  #git-project-branch .tab-menu-action, .project-branch-item .tab-menu-action {
    position: relative !important;
    right: 0px !important;
    bottom: 0px !important; }
  #git-project-branch .menu::after, .project-branch-item .menu::after {
    display: none !important; }
</style>
<script>
  var $branchesDropdown = $('#branches_panel');
  var $tagsDropdown = $('#tags_panel');
  var $searchNameInput = $('.search-branch');
  var concurrentRequestLock = false;
  var filterXSS = window.filterXSS;
  var search_text = "";
  var branch_page_number = 1;
  var branch_total_pager = Math.ceil(8 / 20) || 1
  
  var flag_is_loading = false;
  var flag_page_number = 1;
  var flag_total_pager = Math.ceil(0 / 20) || 1
  
  $branchesDropdown.scroll(function() {
    var branchesPanel = document.getElementById('branches_panel');
    var numOfBranches = $branchesDropdown.children().length;
    if (branchesPanel.clientHeight + branchesPanel.scrollTop + 37 > branchesPanel.scrollHeight && numOfBranches < 8) {
      debounceLoadMoreBranches.call();
    }
  });
  function resetFlagVal() {
    flag_is_loading = false;
    flag_page_number = 1;
    flag_total_pager = 1;
  
    concurrentRequestLock = false
    search_text = "";
    branch_page_number = 1;
    branch_total_pager = 1
  }
  $searchNameInput.on('input', window.globalUtils.debouce(function (e) {
    resetFlagVal()
    var $currentTab = $('.tab-menu-action.active');
    var numOfBranches = $branchesDropdown.children().length;
    var searchWord = $searchNameInput.val().trim();
    search_text = searchWord
    if($currentTab.data('tab') === 'branches') {
      if (searchWord !== "") {
        loadData(searchWord,1);
      } else {
        loadData();
      }
    }
    var numOfTags = $tagsDropdown.children().length;
    if($currentTab.data('tab') === 'tags') {
      if (searchWord !== "") {
        fetchTags(searchWord,1);
      } else {
        fetchTags();
      }
    }
  }, 500));
  
  function toggleNoResultView($popPanel) {
    let no_data_html= `<div class='mt-1 mb-1 d-flex-center'> <span>暂无数据</span> </div>`
    $popPanel.append(no_data_html)
  }
  var debounceLoadMoreBranches = window.globalUtils.debouce(function () {
    if (concurrentRequestLock) return;
    branch_page_number += 1;
    if (branch_page_number > branch_total_pager) return;
    loadData(search_text, branch_page_number);
  }, 350);
  
  function loadData(search, page) {
    if (concurrentRequestLock) { return; }
    concurrentRequestLock = true;
  
    var searchParams = search || "";
    var pageParams = page || 1;
    $.ajax({
      url: "/" + gon.user_project + "/branches/names.json",
      type: 'GET',
      data: {
        search: searchParams,
        page: pageParams,
      },
      dataType: 'json',
      success: function (data) {
        branch_total_pager = data.total_pages;
        var html = '';
  
        if (pageParams === 1) {
          $branchesDropdown.empty();
        }
        data.branches.forEach(function (branch) {
          var protectRule = '';
          var branchName = filterXSS(branch.name);
          var icon = 'gitee:branch'
          if(branch.branch_type.value === 1) {
            var rule = filterXSS(branch.protection_rule.wildcard);
            protectRule = `<i
                class="iconfont icon-shieldlock protected-branch-popup"
                data-title="受保护分支"
                data-content='保护规则： ${rule}'
              >
              </i>`
            icon ='gitee:pen-lock'
          }else if(branch.branch_type.value === 2) {
            icon ='gitee:pen-ban'
          }
          var branchIcon = `<span class="iconify" data-icon=${icon} style="font-size: 13px; margin-right:4px; color:#8C92A4"></span>`
          html += `<div data-value='${branchName}' class="item">
                    ${branchIcon} 
                    <span>${branchName}</span> ${protectRule}
                    </div>`
        });
        $branchesDropdown.append(html);
        $('.protected-branch-popup').popup()
        if (pageParams === 1 && data.count === 0) {
          toggleNoResultView($branchesDropdown);
        }
      },
      complete: function () {
        concurrentRequestLock = false;
      }
    });
  }
  
  
  
  $tagsDropdown.scroll(function() {
    var tagsPanel = document.getElementById('tags_panel');
    var numOfTags = $tagsDropdown.children().length;
    if (tagsPanel.clientHeight + tagsPanel.scrollTop + 37 > tagsPanel.scrollHeight && numOfTags < 0) {
      debounceLoadMore.call();
    }
  });
  var debounceLoadMore = window.globalUtils.debouce(function () {
    if (flag_is_loading) return;
    flag_page_number += 1;
    if (flag_page_number > flag_total_pager) return;
    fetchTags(search_text, flag_page_number);
  }, 350);
  
  function fetchTags(search, page) {
    var searchParams = search || "";
    var pageParams = page || 1;
  
    if (flag_is_loading) return;
    flag_is_loading = true;
  
    $.ajax({
      url: "/" + gon.user_project + "/tags/names.json",
      data: {
        search: searchParams,
        page: pageParams,
      },
      type: "GET",
      xhrFields: {
        withCredentials: true,
      },
      success: function (data) {
        flag_total_pager = data.total_pages;
        if (pageParams === 1) {
          $tagsDropdown.html('');
        }
        data.tags.forEach((tag) => {
          const itemDiv = document.createElement('div');
          itemDiv.classList.add('item');
          itemDiv.setAttribute('data-value', tag.name);
          itemDiv.innerText = window.filterXSS(tag.name);
          $tagsDropdown.append(itemDiv)
        });
        if (pageParams === 1 && data.count === 0) {
          toggleNoResultView($tagsDropdown);
        }
      },
      error: function () {
      },
      complete: function () {
        flag_is_loading = false;
      },
    });
  }
  $('.project-branch-tab-menu').on('click','.tab-menu-item', function (e) {
    var $currentTab = $(this).data('tab')
    if($currentTab === 'branches') {
      $searchNameInput.val('')
      search_text = '';
      loadData()
    }
    if($currentTab === 'tags') {
      $searchNameInput.val('')
      search_text = '';
      fetchTags();
    }
  })
</script>

<script>
  $(function () {
    var curNode = $('.git-project-branch-item')
    if (true ){
      curNode = $('.left-project-branch-item')
    }else {
      curNode = $('.git-project-branch-item')
    }
    Gitee.initTabsInDropdown(curNode.find('#git-project-branch').dropdown({
      fullTextSearch: true,
      selectOnKeydown: false,
      direction: 'downward',
      action: function (text,value,el) {
        var oItemOrInitObject = el[0] || el
        var isNotSelect = oItemOrInitObject.dataset.tab && oItemOrInitObject.dataset.tab === 'branches'
        if(isNotSelect){
          console.warn("You didn't choose a branch")
          return
        }
        var path = $('#path').val();
        var href = ['/gztzdy/01/tree', encodeURIComponent(value), path].join('/');
        window.location.href = href;
        return true
      },
      onNoResults: function (searchTerm) {
        //未找到结果
        return true
      },
    }));
    $('.protected-branch-popup').popup()
  })
</script>

</div>
<div data-init-path='live/py/yangshipin.py' data-repo-path='gztzdy/01' id='project-tree-container'></div>
</div>
<style>
  .left-side-container {
    display: -webkit-box;
    display: -ms-flexbox;
    display: flex;
    -webkit-box-orient: vertical;
    -webkit-box-direction: normal;
        -ms-flex-direction: column;
            flex-direction: column; }
    .left-side-container .file-iconify-item {
      display: -webkit-box;
      display: -ms-flexbox;
      display: flex;
      padding: 8px;
      border-radius: 4px;
      margin-right: 8px;
      width: 32px;
      height: 32px;
      text-align: center; }
      .left-side-container .file-iconify-item:hover {
        background-color: #f5f7fa; }
</style>
<script>
  if (!false && window.Gitee.setFullscreen){
    window.Gitee.setFullscreen(true);
  }else {
    window.Gitee.setFullscreen(false);
  }
</script>
<script src="https://cn-assets.gitee.com/webpacks/vendors_lib-7ff466a6da368d391eda.js" defer="defer"></script>
<script src="https://cn-assets.gitee.com/webpacks/project_tree-672758d9e73d63440022.bundle.js" defer="defer"></script>

</div>
<div class='sixteen wide column right-wrapper' id='sixteen'>
<div class='git-project-content' id='git-project-content'>
<div class='row'>
<div class='git-project-desc-wrapper'>
<div class='ui yellow message no-license' id='user-no-license-message'>
<div class='float-left' style='width: 95%;'>
该仓库未声明开源许可证文件（LICENSE），使用请关注具体项目描述及其代码上游依赖。
<i class='help circle icon'></i>
<div class='ui popup dark'>
项目仓库所选许可证以仓库主分支所使用许可证为准
</div>
</div>
<i class='remove icon' id='remove-no-license-message'></i>
<div class='clearfix'></div>
</div>
<script>
  $('.git-project-desc-wrapper .ui.dropdown').dropdown();
  if (false) {
    gon.project_new_blob_path = "/gztzdy/01/new/d/live/py/yangshipin.py"
    bindShowModal({
      el: $('.no-license .project-license__create'),
      complete: function(data, modal) {
        if (!data.haveNoChoice && !data.data) {
          Flash.show('请选择一项开源许可证')
        } else {
          location.href = gon.project_new_blob_path + '?license=' + data.data
        }
      },
      skip: function () {
        location.href = gon.project_new_blob_path + '?license'
      }
    });
  }
  
  $(".project-admin-action-box .reject").click(function() {
    var reason = $('[name=review-reject-reason]').val();
    if (!reason) {
      Flash.error('请选择不通过理由')
      return
    }
    $.ajax({
      type: 'POST',
      url: "/admin/shumei_content/shumei_check/reject_project_public",
      data: {
        reason: reason,
        status: 'rejected',
        project_id: 32305382
      },
      success: function(result){
        if(result.status == 'success'){
          window.location.reload();
        }else{
          Flash.error(result.message)
        }
      }
    })
  })
  
  $(".project-admin-action-box .approve").click(function(){
  
    $.ajax({
      type: 'POST',
      url: "/admin/shumei_content/shumei_check/reject_project_public",
      data: {
        status: 'approved',
        project_id: 32305382
      },
      success: function(result){
        if(result.status == 'success'){
          window.location.reload();
        }else{
          Flash.error(result.message)
        }
      }
    })
  })
  
  $(".project-admin-action-box .waiting").click(function(){
  
    $.ajax({
      type: 'POST',
      url: "/admin/shumei_content/shumei_check/reject_project_public",
      data: {
        status: 'waiting',
        project_id: 32305382
      },
      success: function(result){
        if(result.status == 'success'){
          window.location.reload();
        }else{
          Flash.error(result.message)
        }
      }
    })
  })
  
  $('i.help.circle.icon').popup({
    popup: '.no-license .ui.popup',
    position: 'right center'
  });
  
  $('#remove-no-license-message').on('click', function() {
    $.cookie("skip_repo_no_license_message_32305382", 'hide', { expires: 365 });
    $('#user-no-license-message').hide();
    return;
  });
</script>
</div>

</div>
<div class='git-project-bread' id='git-project-bread'>
<div class='ui horizontal list mr-1' id='git-branch-dropdown' style='display: none;'>
<div class='item git-project-branch-item'>
<input type="hidden" name="path" id="path" value="live/py/yangshipin.py" />
<div class='ui top left pointing dropdown gradient button dropdown-has-tabs' id='git-project-branch'>
<input type="hidden" name="ref" id="ref" value="d" />
<div class='default text'>
d
</div>
<i class='dropdown icon'></i>
<div class='menu'>
<div class='ui left icon input'>
<span class='dropdown-search-icon iconify' data-icon='gitee:search' style='font-size: 14px;'></span>
<input class='search-branch' placeholder='搜索分支' type='text'>
</div>
<div class='tab-menu project-branch-tab-menu d-flex'>
<div class='tab-menu-item' data-placeholder='搜索分支' data-tab='branches'>
分支 (8)
</div>
<div class='d-align-center' style='flex:1;justify-content:end;'>
<div class='tab-menu-action' data-tab='branches'>
<a class="ui link button" href="/gztzdy/01/branches">管理</a>
</div>
<div class='tab-menu-action' data-tab='tags'>
<a class="ui link button" href="/gztzdy/01/tags">管理</a>
</div>
</div>
</div>
<div class='tab scrolling menu' data-tab='branches' id='branches_panel'>
<div data-value="d" class="item" title="d"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>d</span></div>
<div data-value="k" class="item" title="k"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>k</span></div>
<div data-value="h" class="item" title="h"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>h</span></div>
<div data-value="e" class="item" title="e"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>e</span></div>
<div data-value="gz" class="item" title="gz"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>gz</span></div>
<div data-value="iptvgz" class="item" title="iptvgz"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>iptvgz</span></div>
<div data-value="lkh" class="item" title="lkh"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>lkh</span></div>
<div data-value="logo" class="item" title="logo"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>logo</span></div>
</div>
</div>
</div>
<style>
  .iconfont.icon-shieldlock {
    color: #8c92a4;
  }
  .dropdown-search-icon {
    position: absolute;
    top: 8px;
    left: 11px;
  }
</style>
<style>
  #git-project-branch .project-branch-tab-menu, .project-branch-item .project-branch-tab-menu {
    padding-left: 0px !important;
    padding-right: 0px !important;
    margin: 0 11px !important;
    border-bottom: 1px solid #dfe3e9 !important; }
  #git-project-branch .ui.dropdown .menu, .project-branch-item .ui.dropdown .menu {
    width: 360px !important; }
    #git-project-branch .ui.dropdown .menu .item, .project-branch-item .ui.dropdown .menu .item {
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap; }
  #git-project-branch .tab-menu-actions, .project-branch-item .tab-menu-actions {
    position: absolute;
    right: 0px !important;
    bottom: 0.357em; }
  #git-project-branch .tab-menu-action, .project-branch-item .tab-menu-action {
    position: relative !important;
    right: 0px !important;
    bottom: 0px !important; }
  #git-project-branch .menu::after, .project-branch-item .menu::after {
    display: none !important; }
</style>
<script>
  var $branchesDropdown = $('#branches_panel');
  var $tagsDropdown = $('#tags_panel');
  var $searchNameInput = $('.search-branch');
  var concurrentRequestLock = false;
  var filterXSS = window.filterXSS;
  var search_text = "";
  var branch_page_number = 1;
  var branch_total_pager = Math.ceil(8 / 20) || 1
  
  var flag_is_loading = false;
  var flag_page_number = 1;
  var flag_total_pager = Math.ceil(0 / 20) || 1
  
  $branchesDropdown.scroll(function() {
    var branchesPanel = document.getElementById('branches_panel');
    var numOfBranches = $branchesDropdown.children().length;
    if (branchesPanel.clientHeight + branchesPanel.scrollTop + 37 > branchesPanel.scrollHeight && numOfBranches < 8) {
      debounceLoadMoreBranches.call();
    }
  });
  function resetFlagVal() {
    flag_is_loading = false;
    flag_page_number = 1;
    flag_total_pager = 1;
  
    concurrentRequestLock = false
    search_text = "";
    branch_page_number = 1;
    branch_total_pager = 1
  }
  $searchNameInput.on('input', window.globalUtils.debouce(function (e) {
    resetFlagVal()
    var $currentTab = $('.tab-menu-action.active');
    var numOfBranches = $branchesDropdown.children().length;
    var searchWord = $searchNameInput.val().trim();
    search_text = searchWord
    if($currentTab.data('tab') === 'branches') {
      if (searchWord !== "") {
        loadData(searchWord,1);
      } else {
        loadData();
      }
    }
    var numOfTags = $tagsDropdown.children().length;
    if($currentTab.data('tab') === 'tags') {
      if (searchWord !== "") {
        fetchTags(searchWord,1);
      } else {
        fetchTags();
      }
    }
  }, 500));
  
  function toggleNoResultView($popPanel) {
    let no_data_html= `<div class='mt-1 mb-1 d-flex-center'> <span>暂无数据</span> </div>`
    $popPanel.append(no_data_html)
  }
  var debounceLoadMoreBranches = window.globalUtils.debouce(function () {
    if (concurrentRequestLock) return;
    branch_page_number += 1;
    if (branch_page_number > branch_total_pager) return;
    loadData(search_text, branch_page_number);
  }, 350);
  
  function loadData(search, page) {
    if (concurrentRequestLock) { return; }
    concurrentRequestLock = true;
  
    var searchParams = search || "";
    var pageParams = page || 1;
    $.ajax({
      url: "/" + gon.user_project + "/branches/names.json",
      type: 'GET',
      data: {
        search: searchParams,
        page: pageParams,
      },
      dataType: 'json',
      success: function (data) {
        branch_total_pager = data.total_pages;
        var html = '';
  
        if (pageParams === 1) {
          $branchesDropdown.empty();
        }
        data.branches.forEach(function (branch) {
          var protectRule = '';
          var branchName = filterXSS(branch.name);
          var icon = 'gitee:branch'
          if(branch.branch_type.value === 1) {
            var rule = filterXSS(branch.protection_rule.wildcard);
            protectRule = `<i
                class="iconfont icon-shieldlock protected-branch-popup"
                data-title="受保护分支"
                data-content='保护规则： ${rule}'
              >
              </i>`
            icon ='gitee:pen-lock'
          }else if(branch.branch_type.value === 2) {
            icon ='gitee:pen-ban'
          }
          var branchIcon = `<span class="iconify" data-icon=${icon} style="font-size: 13px; margin-right:4px; color:#8C92A4"></span>`
          html += `<div data-value='${branchName}' class="item">
                    ${branchIcon} 
                    <span>${branchName}</span> ${protectRule}
                    </div>`
        });
        $branchesDropdown.append(html);
        $('.protected-branch-popup').popup()
        if (pageParams === 1 && data.count === 0) {
          toggleNoResultView($branchesDropdown);
        }
      },
      complete: function () {
        concurrentRequestLock = false;
      }
    });
  }
  
  
  
  $tagsDropdown.scroll(function() {
    var tagsPanel = document.getElementById('tags_panel');
    var numOfTags = $tagsDropdown.children().length;
    if (tagsPanel.clientHeight + tagsPanel.scrollTop + 37 > tagsPanel.scrollHeight && numOfTags < 0) {
      debounceLoadMore.call();
    }
  });
  var debounceLoadMore = window.globalUtils.debouce(function () {
    if (flag_is_loading) return;
    flag_page_number += 1;
    if (flag_page_number > flag_total_pager) return;
    fetchTags(search_text, flag_page_number);
  }, 350);
  
  function fetchTags(search, page) {
    var searchParams = search || "";
    var pageParams = page || 1;
  
    if (flag_is_loading) return;
    flag_is_loading = true;
  
    $.ajax({
      url: "/" + gon.user_project + "/tags/names.json",
      data: {
        search: searchParams,
        page: pageParams,
      },
      type: "GET",
      xhrFields: {
        withCredentials: true,
      },
      success: function (data) {
        flag_total_pager = data.total_pages;
        if (pageParams === 1) {
          $tagsDropdown.html('');
        }
        data.tags.forEach((tag) => {
          const itemDiv = document.createElement('div');
          itemDiv.classList.add('item');
          itemDiv.setAttribute('data-value', tag.name);
          itemDiv.innerText = window.filterXSS(tag.name);
          $tagsDropdown.append(itemDiv)
        });
        if (pageParams === 1 && data.count === 0) {
          toggleNoResultView($tagsDropdown);
        }
      },
      error: function () {
      },
      complete: function () {
        flag_is_loading = false;
      },
    });
  }
  $('.project-branch-tab-menu').on('click','.tab-menu-item', function (e) {
    var $currentTab = $(this).data('tab')
    if($currentTab === 'branches') {
      $searchNameInput.val('')
      search_text = '';
      loadData()
    }
    if($currentTab === 'tags') {
      $searchNameInput.val('')
      search_text = '';
      fetchTags();
    }
  })
</script>

<script>
  $(function () {
    var curNode = $('.git-project-branch-item')
    if (true ){
      curNode = $('.left-project-branch-item')
    }else {
      curNode = $('.git-project-branch-item')
    }
    Gitee.initTabsInDropdown(curNode.find('#git-project-branch').dropdown({
      fullTextSearch: true,
      selectOnKeydown: false,
      direction: 'downward',
      action: function (text,value,el) {
        var oItemOrInitObject = el[0] || el
        var isNotSelect = oItemOrInitObject.dataset.tab && oItemOrInitObject.dataset.tab === 'branches'
        if(isNotSelect){
          console.warn("You didn't choose a branch")
          return
        }
        var path = $('#path').val();
        var href = ['/gztzdy/01/tree', encodeURIComponent(value), path].join('/');
        window.location.href = href;
        return true
      },
      onNoResults: function (searchTerm) {
        //未找到结果
        return true
      },
    }));
    $('.protected-branch-popup').popup()
  })
</script>

</div>
</div>
<div class='git-project-right-actions pull-right'>
<div class='ui basic orange button' id='btn-dl-or-clone'>
克隆/下载
<i class='dropdown icon'></i>
</div>
<div class='ui small modal' id='git-project-download-panel'>
<i class='iconfont icon-close close'></i>
<div class='header'>
克隆/下载
</div>
<div class='content'>
<div class='ui secondary pointing menu mb-2 menu-container'>
<a class='item active' data-text='' data-type='http' data-url='https://gitee.com/gztzdy/01.git'>HTTPS</a>
<a class='item' data-text='' data-type='ssh' data-url='git@gitee.com:gztzdy/01.git'>SSH</a>
<a class='item' data-text="该仓库未启用SVN访问，请仓库管理员前往【&lt;a target='_blank' href=/gztzdy/01/settings#function&gt;仓库设置&lt;/a&gt;】开启。" data-type='svn' data-url=''>SVN</a>
<a class='item' data-text="该仓库未启用SVN访问，请仓库管理员前往【&lt;a target='_blank' href=/gztzdy/01/settings#function&gt;仓库设置&lt;/a&gt;】开启。" data-type='svn_ssh' data-url=''>SVN+SSH</a>
<a class="button-box ui basic orange button" href="/gztzdy/01/repository/archive/d.zip"><i class='icon download'></i>
下载ZIP
</a></div>
<div class='ui fluid right labeled small input download-url-panel mb-2'>
<input type="text" name="project_url_clone" id="project_url_clone" value="https://gitee.com/gztzdy/01.git" onclick="focus();select()" readonly="readonly" />
<div class='ui basic label copy-icon-box'>
<i class='icon iconfont icon-clone mr-0 btn-copy-clone' data-clipboard-target='#project_url_clone' id='btn-copy-project_clone_url1'></i>
</div>
</div>
<div class='tip-box mb-2'>
提示
</div>
<div class='mb-1 clone-url-title'>
下载代码请复制以下命令到终端执行
</div>
<div class='ui fluid right labeled small input download-url-panel mb-2'>
<input type="text" name="project_clone_url" id="project_clone_url" value="https://gitee.com/gztzdy/01.git" onclick="focus();select()" readonly="readonly" />
<div class='ui basic label copy-icon-box'>
<i class='icon iconfont icon-clone mr-0 btn-copy-clone' data-clipboard-target='#project_clone_url' id='btn-copy-project_clone_url'></i>
</div>
</div>
<div class='ui fluid right labeled warning-text forbid-warning-text'>

</div>
<div class='http-ssh-item mb-2'>
<div>
为确保你提交的代码身份被 Gitee 正确识别，请执行以下命令完成配置
</div>
<div class='textarea-box mt-2'>
<textarea class='textarea-content-box' id='global-config-clone' readonly>git config --global user.name userName &#10git config --global user.email userEmail</textarea>
<i class='icon iconfont icon-clone mr-2 btn-copy-clone text-dark' data-clipboard-target='#global-config-clone' id='btn-copy-global-config'></i>
</div>
</div>
<div class='ssh-item item-panel-box'>
<div class='mb-2'>
初次使用 SSH 协议进行代码克隆、推送等操作时，需按下述提示完成 SSH 配置
</div>
<div class='mb-1'>
<span>1</span>
生成 RSA 密钥
</div>
<div class='ui fluid right labeled small input mb-2'>
<input type="text" name="ssh_keygen_clone" id="ssh_keygen_clone" value="ssh-keygen -t rsa" onclick="focus();select()" readonly="readonly" />
<div class='ui basic label copy-icon-box'>
<i class='icon iconfont icon-clone mr-0 btn-copy-clone' data-clipboard-target='#ssh_keygen_clone' id='btn-copy-ssh_keygen'></i>
</div>
</div>
<div class='mb-1'>
<span>2</span>
获取 RSA 公钥内容，并配置到<a href='/profile/sshkeys' target="_blank"> SSH公钥 </a> 中
</div>
<div class='ui fluid right labeled small input mb-2'>
<input type="text" name="id_rsa_clone" id="id_rsa_clone" value="cat ~/.ssh/id_rsa.pub" onclick="focus();select()" readonly="readonly" />
<div class='ui basic label copy-icon-box'>
<i class='icon iconfont icon-clone mr-0 btn-copy-clone' data-clipboard-target='#id_rsa_clone' id='btn-copy-d_rsa'></i>
</div>
</div>
</div>
<div class='svn-item item-panel-box'>
<div class='mb-1 mt-2'>
在 Gitee 上使用 SVN，请访问<a href='https://help.gitee.com/enterprise/code-manage/%E4%BB%A3%E7%A0%81%E6%89%98%E7%AE%A1/%E4%BB%A3%E7%A0%81%E4%BB%93%E5%BA%93/Gitee%20SVN%E6%94%AF%E6%8C%81' target="_blank"> 使用指南 </a>
</div>
</div>
<div class='http-item item-panel-box'>
<div class='mb-2 mt-2'>
使用 HTTPS 协议时，命令行会出现如下账号密码验证步骤。基于安全考虑，Gitee 建议<a href='/profile/personal_access_tokens' target="_blank"> 配置并使用私人令牌 </a>替代登录密码进行克隆、推送等操作
</div>
<div>Username for 'https://gitee.com': userName</div>
<div class='mb-1'>
<span>Password for 'https://userName@gitee.com':</span>
<span>#</span>
<span>
私人令牌
</span>
</div>
</div>
</div>
</div>
<style>
  #git-project-download-panel {
    top: 90px !important; }
    #git-project-download-panel input {
      color: #40485b !important; }
    #git-project-download-panel .textarea-box {
      width: 100%;
      height: 60px;
      color: #9d9d9d;
      border-radius: 2px;
      background-color: #F5F5F5 !important;
      display: -webkit-box;
      display: -ms-flexbox;
      display: flex;
      -webkit-box-align: center;
          -ms-flex-align: center;
              align-items: center; }
    #git-project-download-panel .menu-container {
      font-weight: bold;
      border-color: rgba(0, 0, 0, 0.1) !important;
      border-bottom: 1px solid rgba(0, 0, 0, 0.1) !important; }
      #git-project-download-panel .menu-container .item {
        padding: 7px 12px !important; }
    #git-project-download-panel .hr-item {
      color: rgba(39, 41, 43, 0.15) !important; }
    #git-project-download-panel .textarea-content-box {
      width: 100%;
      height: 60px;
      resize: none;
      border: 0px !important;
      background-color: #F5F5F5 !important;
      color: #40485b !important; }
    #git-project-download-panel .btn-copy-clone {
      cursor: pointer;
      color: rgba(0, 0, 0, 0.87) !important; }
    #git-project-download-panel .copy-icon-box {
      background-color: #F5F5F5 !important;
      border-left: 0px !important; }
    #git-project-download-panel .button-box {
      border: 0px !important;
      float: right !important;
      padding-right: 0 !important; }
    #git-project-download-panel .tip-box {
      border-bottom: 1px solid rgba(0, 0, 0, 0.1) !important;
      padding-bottom: 4px;
      font-weight: 700; }
    #git-project-download-panel .popup-container {
      padding: 8px 12px 4px 12px;
      text-align: center;
      font-size: 14px; }
      #git-project-download-panel .popup-container .ok {
        margin: 12px auto;
        width: 25%;
        min-width: 125px;
        display: block; }
      #git-project-download-panel .popup-container .cancel {
        margin-left: 0; }
</style>
<script>
  $(function () {
    var $btnClone = $('#btn-dl-or-clone')
    var $modalDownload = $('#git-project-download-panel');
    var $input = $('#project_clone_url')
    var $inputUrl = $('#project_url_clone')
    var cloneUrlTitle= $('.clone-url-title')
  
    $('#btn-dl-or-clone').on('click', function (e) {
      e.preventDefault();
      $modalDownload.modal('show');
    })
  
    $modalDownload.find('.menu > .item').on('click', function(e) {
      var $item = $(this).addClass('active');
      $item.siblings().removeClass('active');
      var dataUrl = $item.attr('data-url');
      var cloneUrl = $item.attr('data-url');
      var dataType = $item.attr('data-type')
      var cloneToLocal = '下载代码请复制以下命令到终端执行'
      if(dataType=='http'){
        $modalDownload.find('.http-item').show();
        $('.content > .item-panel-box:not(.http-item)').hide();
        $modalDownload.find('.http-ssh-item').show();
        cloneUrl = 'git clone '+dataUrl
      }else if(dataType=='ssh'){
        $modalDownload.find('.ssh-item').show();
        $('.content > .item-panel-box:not(.ssh-item)').hide();
        $modalDownload.find('.http-ssh-item').show();
        cloneUrl = 'git clone '+dataUrl
      }else if(dataType=='svn') {
        $('.content > .item-panel-box:not(.svn-item)').hide();
        $modalDownload.find('.svn-item').show();
        $modalDownload.find('.http-ssh-item').hide();
        cloneUrl = 'svn checkout '+dataUrl
      }else {
        $('.content > .item-panel-box:not(.svn-item)').hide();
        $modalDownload.find('.svn-item').show();
        $modalDownload.find('.http-ssh-item').hide();
        cloneUrl = 'svn checkout '+dataUrl
      }
      if (dataUrl) {
        $modalDownload.find('.download-url-panel').show();
        $input.val(cloneUrl);
        $inputUrl.val(dataUrl)
        cloneUrlTitle.show();
        $modalDownload.find('.forbid-warning-text').html('');
      } else {
        $modalDownload.find('.download-url-panel').hide();
        //$modalDownload.find('.svn-item').hide();
        cloneUrlTitle.hide();
        $modalDownload.find('.forbid-warning-text').html($item.attr('data-text') || '');
      }
      $.cookie('remote_way', $item.attr('data-type'), { expires: 365, path: '/' });
    }).filter('[data-type="' + ($.cookie('remote_way') || 'http') + '"]').trigger('click');
  
    $('.btn-copy-clone').popup({
      content: '点击复制',
    }).on('click', function(e) {
      e.stopPropagation();
      return false;
    }).each(function(_, btnCopy) {
      var $btnCopy = $(btnCopy);
      new Clipboard(btnCopy).on('success', function() {
        $btnCopy.popup('destroy').popup({
          content: '已复制',
          on: 'manual'
        }).popup('show');
        setTimeout(function() {
          $btnCopy.popup('destroy').popup({
            content: '点击复制'
          });
        }, 2000);
      });
    });
    var $downloadBtn= $('.unlogin-download-btn')
    var $popupContainer = $('.popup-container')
    $downloadBtn.popup({
      popup : $('.custom.popup'),
      position   : 'bottom right',
    }).on('click', function(e) {
      $downloadBtn.popup('destroy').popup({
        popup : $('.custom.popup'),
        on: 'manual',
        position   : 'bottom right',
      }).popup('show');
      setTimeout(function() {
        $downloadBtn.popup('hide');
      }, 2000);
  
    })
  })
</script>

</div>
<div class='d-inline pull-right' id='git-project-root-actions'>
<div class='ui horizontal list repo-action-list d-flex d-align-center repo-action-list-right'>
<div class='item search-box-container'>
<div class='ui icon input search-input' id='search-box'>
<input class='search-file-name' maxlength='40' placeholder='搜索文件' type='text'>
</div>
<a class='d-flex d-align-center head-search-file-btn' id='search-file-btn'>
<span class='iconify' data-icon='gitee:search' style='font-size: 16px;color:#979CAC;margin-right:10px'></span>
</a>
<div class='filter-file-container' style='display: none;'></div>
</div>
<script>
  (function() {
    const $dropdown = $('#git-tree-file[data-id="git-tree-file"]');
    const dropdownEl = $dropdown[0];
    const $plusBox = $dropdown.closest('.plus-box');
    const dropdownAppendToBody = false;
    let allowHide = true;
  
    if (dropdownAppendToBody) {
      document.body.addEventListener('click', function(e) {
        allowHide = true;
        let current = e.target;
        while (current !== null) {
          if (current === dropdownEl) {
            allowHide = false;
            break;
          }
          current = current.parentElement;
        }
        if (allowHide) $dropdown.dropdown('hide');
      }, true);
    }
  
    $dropdown.dropdown({
      action: 'hide',
      onHide: function () {
        $plusBox.removeClass('click-active');
  
        return allowHide;
      },
      onShow: function () {
        $plusBox.addClass('click-active');
  
        if (!dropdownAppendToBody) return;
        const $wrapper = this.$menuWrapper || $('<div class="ui top dropdown active visible"></div>');
        const offset = $(this).offset();
        $wrapper.css({
          position: 'absolute',
          top: offset.top,
          left: offset.left,
          marginTop: '1rem',
          zIndex: 1000
        });
  
        if (this.loaded) return;
  
        // destroy prev dropdown
        document.querySelectorAll('.ui.dropdown[data-prev-dropdown]').forEach(function(el) {
          el.parentNode.removeChild(el);
        });
        const $menu = $(this).find('.menu');
        $menu.css({
          display: 'block',
          border: '1px solid rgba(34,36,38,0.15)',
          borderRadius: '4px',
          boxShadow: '0px 2px 3px 0px rgba(34, 36, 38, 0.15)'
        });
        // 移动到 body
        $wrapper.append($menu);
        $wrapper.appendTo('body');
        $wrapper.attr('data-prev-dropdown', '');
        this.$menuWrapper = $wrapper;
        this.loaded = true;
      }
    });
  })();
  
  $('#git-project-root-actions #git-tree-file').on('click', function() {
    $('#git-project-root-actions .plus-box').addClass('click-active')
    $('#git-project-root-actions .repo-dropdown-box').addClass('transition visible')
  })
  
  $('.disabled-upload-readonly').popup({
    content: "只读目录不允许上传文件",
    className: {
      popup: 'ui popup',
    },
    position: 'bottom center',
  })
  $('.disabled-create-folder').popup({
    content: "只读目录不允许创建目录",
    className: {
      popup: 'ui popup',
    },
    position: 'bottom center',
  })
  $('.disabled-create-file').popup({
    content: "只读目录不允许创建文件",
    className: {
      popup: 'ui popup',
    },
    position: 'bottom center',
  })
  $('.disabled-create-submodule').popup({
    content: "只读目录不允许创建子模块",
    className: {
      popup: 'ui popup',
    },
    position: 'bottom center',
  })
  $('.disabled-upload-readonly, .disabled-create-folder, .disabled-create-file, .disabled-create-submodule').click(function() {
    return false
  })
</script>
<style>
  .disabled-upload-readonly, .disabled-create-file, .disabled-create-folder, .disabled-create-submodule {
    background-color: #dcddde !important;
    color: rgba(0, 0, 0, 0.4) !important;
    opacity: 0.3 !important;
    background-image: none !important;
    -webkit-box-shadow: none !important;
            box-shadow: none !important; }
</style>

<div class='item compare-box' data-content='对比视图'>
<a class="ui d-flex d-align-center webide" target="_blank" href="/gztzdy/01/compare/d...d"><span class='iconify' data-icon='gitee:diff' style='font-size: 16px;color:#979CAC;margin-right:12px'></span>
</a></div>
</div>
<script>
  $('.webIDE-box').popup()
  $('.compare-box').popup()
</script>
<script src="https://cn-assets.gitee.com/assets/file_search/app-21e8df8af6aa09b8995390509269205b.js"></script>
<style>
  .filter-file-container-hide {
    display: none !important; }
</style>

</div>
<div class='breadcrumb_path path-breadcrumb-contrainer' id='git-project-breadcrumb'>
<div class='ui breadcrumb path project-path-breadcrumb d-flex' id='path-breadcrumb'>
<div class='mr-1 hide' id='file-iconify-wrapper'>
<div class='file-iconify-item d-align-center mr-1' onclick="$('.project-left-side-contaner').show();$('#file-iconify-wrapper').addClass('hide').removeClass('d-align-center');">
<span class='iconify' data-icon='gitee:sidebar-collapse' style='font-size: 16px;'></span>
</div>
<div class='left-project-branch-item project-branch-item' style='display: inline-block;'>
<input type="hidden" name="path" id="path" value="live/py/yangshipin.py" />
<div class='ui top left pointing dropdown gradient button dropdown-has-tabs' id='git-project-branch'>
<input type="hidden" name="ref" id="ref" value="d" />
<div class='default text'>
d
</div>
<i class='dropdown icon'></i>
<div class='menu'>
<div class='ui left icon input'>
<span class='dropdown-search-icon iconify' data-icon='gitee:search' style='font-size: 14px;'></span>
<input class='search-branch' placeholder='搜索分支' type='text'>
</div>
<div class='tab-menu project-branch-tab-menu d-flex'>
<div class='tab-menu-item' data-placeholder='搜索分支' data-tab='branches'>
分支 (8)
</div>
<div class='d-align-center' style='flex:1;justify-content:end;'>
<div class='tab-menu-action' data-tab='branches'>
<a class="ui link button" href="/gztzdy/01/branches">管理</a>
</div>
<div class='tab-menu-action' data-tab='tags'>
<a class="ui link button" href="/gztzdy/01/tags">管理</a>
</div>
</div>
</div>
<div class='tab scrolling menu' data-tab='branches' id='branches_panel'>
<div data-value="d" class="item" title="d"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>d</span></div>
<div data-value="k" class="item" title="k"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>k</span></div>
<div data-value="h" class="item" title="h"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>h</span></div>
<div data-value="e" class="item" title="e"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>e</span></div>
<div data-value="gz" class="item" title="gz"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>gz</span></div>
<div data-value="iptvgz" class="item" title="iptvgz"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>iptvgz</span></div>
<div data-value="lkh" class="item" title="lkh"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>lkh</span></div>
<div data-value="logo" class="item" title="logo"><span class="iconify" data-icon="gitee:branch" style="font-size: 13px;margin-right:4px; color:#8C92A4"></span> <span>logo</span></div>
</div>
</div>
</div>
<style>
  .iconfont.icon-shieldlock {
    color: #8c92a4;
  }
  .dropdown-search-icon {
    position: absolute;
    top: 8px;
    left: 11px;
  }
</style>
<style>
  #git-project-branch .project-branch-tab-menu, .project-branch-item .project-branch-tab-menu {
    padding-left: 0px !important;
    padding-right: 0px !important;
    margin: 0 11px !important;
    border-bottom: 1px solid #dfe3e9 !important; }
  #git-project-branch .ui.dropdown .menu, .project-branch-item .ui.dropdown .menu {
    width: 360px !important; }
    #git-project-branch .ui.dropdown .menu .item, .project-branch-item .ui.dropdown .menu .item {
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap; }
  #git-project-branch .tab-menu-actions, .project-branch-item .tab-menu-actions {
    position: absolute;
    right: 0px !important;
    bottom: 0.357em; }
  #git-project-branch .tab-menu-action, .project-branch-item .tab-menu-action {
    position: relative !important;
    right: 0px !important;
    bottom: 0px !important; }
  #git-project-branch .menu::after, .project-branch-item .menu::after {
    display: none !important; }
</style>
<script>
  var $branchesDropdown = $('#branches_panel');
  var $tagsDropdown = $('#tags_panel');
  var $searchNameInput = $('.search-branch');
  var concurrentRequestLock = false;
  var filterXSS = window.filterXSS;
  var search_text = "";
  var branch_page_number = 1;
  var branch_total_pager = Math.ceil(8 / 20) || 1
  
  var flag_is_loading = false;
  var flag_page_number = 1;
  var flag_total_pager = Math.ceil(0 / 20) || 1
  
  $branchesDropdown.scroll(function() {
    var branchesPanel = document.getElementById('branches_panel');
    var numOfBranches = $branchesDropdown.children().length;
    if (branchesPanel.clientHeight + branchesPanel.scrollTop + 37 > branchesPanel.scrollHeight && numOfBranches < 8) {
      debounceLoadMoreBranches.call();
    }
  });
  function resetFlagVal() {
    flag_is_loading = false;
    flag_page_number = 1;
    flag_total_pager = 1;
  
    concurrentRequestLock = false
    search_text = "";
    branch_page_number = 1;
    branch_total_pager = 1
  }
  $searchNameInput.on('input', window.globalUtils.debouce(function (e) {
    resetFlagVal()
    var $currentTab = $('.tab-menu-action.active');
    var numOfBranches = $branchesDropdown.children().length;
    var searchWord = $searchNameInput.val().trim();
    search_text = searchWord
    if($currentTab.data('tab') === 'branches') {
      if (searchWord !== "") {
        loadData(searchWord,1);
      } else {
        loadData();
      }
    }
    var numOfTags = $tagsDropdown.children().length;
    if($currentTab.data('tab') === 'tags') {
      if (searchWord !== "") {
        fetchTags(searchWord,1);
      } else {
        fetchTags();
      }
    }
  }, 500));
  
  function toggleNoResultView($popPanel) {
    let no_data_html= `<div class='mt-1 mb-1 d-flex-center'> <span>暂无数据</span> </div>`
    $popPanel.append(no_data_html)
  }
  var debounceLoadMoreBranches = window.globalUtils.debouce(function () {
    if (concurrentRequestLock) return;
    branch_page_number += 1;
    if (branch_page_number > branch_total_pager) return;
    loadData(search_text, branch_page_number);
  }, 350);
  
  function loadData(search, page) {
    if (concurrentRequestLock) { return; }
    concurrentRequestLock = true;
  
    var searchParams = search || "";
    var pageParams = page || 1;
    $.ajax({
      url: "/" + gon.user_project + "/branches/names.json",
      type: 'GET',
      data: {
        search: searchParams,
        page: pageParams,
      },
      dataType: 'json',
      success: function (data) {
        branch_total_pager = data.total_pages;
        var html = '';
  
        if (pageParams === 1) {
          $branchesDropdown.empty();
        }
        data.branches.forEach(function (branch) {
          var protectRule = '';
          var branchName = filterXSS(branch.name);
          var icon = 'gitee:branch'
          if(branch.branch_type.value === 1) {
            var rule = filterXSS(branch.protection_rule.wildcard);
            protectRule = `<i
                class="iconfont icon-shieldlock protected-branch-popup"
                data-title="受保护分支"
                data-content='保护规则： ${rule}'
              >
              </i>`
            icon ='gitee:pen-lock'
          }else if(branch.branch_type.value === 2) {
            icon ='gitee:pen-ban'
          }
          var branchIcon = `<span class="iconify" data-icon=${icon} style="font-size: 13px; margin-right:4px; color:#8C92A4"></span>`
          html += `<div data-value='${branchName}' class="item">
                    ${branchIcon} 
                    <span>${branchName}</span> ${protectRule}
                    </div>`
        });
        $branchesDropdown.append(html);
        $('.protected-branch-popup').popup()
        if (pageParams === 1 && data.count === 0) {
          toggleNoResultView($branchesDropdown);
        }
      },
      complete: function () {
        concurrentRequestLock = false;
      }
    });
  }
  
  
  
  $tagsDropdown.scroll(function() {
    var tagsPanel = document.getElementById('tags_panel');
    var numOfTags = $tagsDropdown.children().length;
    if (tagsPanel.clientHeight + tagsPanel.scrollTop + 37 > tagsPanel.scrollHeight && numOfTags < 0) {
      debounceLoadMore.call();
    }
  });
  var debounceLoadMore = window.globalUtils.debouce(function () {
    if (flag_is_loading) return;
    flag_page_number += 1;
    if (flag_page_number > flag_total_pager) return;
    fetchTags(search_text, flag_page_number);
  }, 350);
  
  function fetchTags(search, page) {
    var searchParams = search || "";
    var pageParams = page || 1;
  
    if (flag_is_loading) return;
    flag_is_loading = true;
  
    $.ajax({
      url: "/" + gon.user_project + "/tags/names.json",
      data: {
        search: searchParams,
        page: pageParams,
      },
      type: "GET",
      xhrFields: {
        withCredentials: true,
      },
      success: function (data) {
        flag_total_pager = data.total_pages;
        if (pageParams === 1) {
          $tagsDropdown.html('');
        }
        data.tags.forEach((tag) => {
          const itemDiv = document.createElement('div');
          itemDiv.classList.add('item');
          itemDiv.setAttribute('data-value', tag.name);
          itemDiv.innerText = window.filterXSS(tag.name);
          $tagsDropdown.append(itemDiv)
        });
        if (pageParams === 1 && data.count === 0) {
          toggleNoResultView($tagsDropdown);
        }
      },
      error: function () {
      },
      complete: function () {
        flag_is_loading = false;
      },
    });
  }
  $('.project-branch-tab-menu').on('click','.tab-menu-item', function (e) {
    var $currentTab = $(this).data('tab')
    if($currentTab === 'branches') {
      $searchNameInput.val('')
      search_text = '';
      loadData()
    }
    if($currentTab === 'tags') {
      $searchNameInput.val('')
      search_text = '';
      fetchTags();
    }
  })
</script>

<script>
  $(function () {
    var curNode = $('.git-project-branch-item')
    if (true ){
      curNode = $('.left-project-branch-item')
    }else {
      curNode = $('.git-project-branch-item')
    }
    Gitee.initTabsInDropdown(curNode.find('#git-project-branch').dropdown({
      fullTextSearch: true,
      selectOnKeydown: false,
      direction: 'downward',
      action: function (text,value,el) {
        var oItemOrInitObject = el[0] || el
        var isNotSelect = oItemOrInitObject.dataset.tab && oItemOrInitObject.dataset.tab === 'branches'
        if(isNotSelect){
          console.warn("You didn't choose a branch")
          return
        }
        var path = $('#path').val();
        var href = ['/gztzdy/01/tree', encodeURIComponent(value), path].join('/');
        window.location.href = href;
        return true
      },
      onNoResults: function (searchTerm) {
        //未找到结果
        return true
      },
    }));
    $('.protected-branch-popup').popup()
  })
</script>

</div>
</div>
<div class='tree-breadcrumb-wrapper'>
<a data-direction="back" class="section repo-name" style="font-weight: bold" href="/gztzdy/01/tree/d">01
</a><div class='divider'>
/
</div>
<strong>
<a data-direction="back" data-path="live" class="section cblue" href="/gztzdy/01/tree/d/live">live
</a></strong>
<div class='divider'>
/
</div>
<strong>
<a data-direction="back" data-path="live/py" class="section cblue" href="/gztzdy/01/tree/d/live/py">py
</a></strong>
<div class='divider'>
/
</div>
<strong>
yangshipin.py
</strong>
<i class='iconfont icon-clone ml-1' data-clipboard-text='live/py/yangshipin.py' id='btn-copy-file-path'></i>
</div>
</div>
<style>
  #btn-copy-file-path {
    vertical-align: middle;
    cursor: pointer;
  }
  .file-iconify-item {
      display: inline-block !important;
      cursor: pointer;
      border-radius: 4px;
      margin-right: 8px;
      cursor: pointer;
      width: 32px;
      height: 32px;
      text-align: center;
      &:hover {
        background-color: #F5F7FA
      }
    }
  .dropdown.project-branch-item {
    #git-project-branch {
      min-width: 92px !important;
    }
    .icon.dropdown {
      float: right !important;
      margin-top: 2px !important
    }
    .ui.dropdown .menu.transition.visible {
      min-width: 288px !important;
      max-width: 360px !important
      .item {
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
      }
    }
  }
</style>
<script>
  $btnCopy = $('#btn-copy-file-path')
  $btnCopy.popup({
    content: '复制路径'
  })
  
  if ($btnCopy[0]) {
    new Clipboard($btnCopy[0]).on('success', function() {
      $btnCopy.popup('destroy').popup({
        content: '已复制',
        on: 'manual'
      }).popup('show');
      setTimeout(function () {
        $btnCopy.popup('destroy').popup({
          content: '复制路径'
        });
      }, 2000)
    });
  }
</script>


</div>
<div class='ui horizontal list repo-action-list branches-tags' style='display: none;'>
<div class='item'>
<a class="ui blank button" href="/gztzdy/01/branches"><i class='iconfont icon-branches'></i>
分支 8
</a></div>
<div class='item mr-3'>
<a class="ui blank button" href="/gztzdy/01/tags"><i class='iconfont icon-tag'></i>
标签 0
</a></div>
</div>
</div>
<script src="https://cn-assets.gitee.com/webpacks/parse_blob_form_scheme-f8071962be0eddc2e320.bundle.js"></script>
<script>
  if(window.gon.locale == 'en')
    $('.branches-tags').css('margin-top', '12px')
   // 仓库页面切换路径时: 刷新 yaml 错误检查
  $(window).on('pjax-complete:file-show', function () {
    window.parseBlobFormScheme && window.parseBlobFormScheme($('.js-blob-data').data('blob'));
  });
</script>

<style>
  .ui.dropdown .menu > .header {
    text-transform: none; }
</style>
<script>
  (function(){
    function pathAutoRender() {
      var $parent = $('#git-project-bread'),
          $child = $('#git-project-bread').children('.ui.horizontal.list'),
          mainWidth = 0;
      $child.each(function (i,item) {
        mainWidth += $(item).width()
      });
      $('.breadcrumb.path.fork-path').remove();
      if (mainWidth > 995) {
        $('#path-breadcrumb').hide();
        $parent.append('<div class="ui breadcrumb path fork-path">' + $('#path-breadcrumb').html() + '<div/>')
      } else {
        $('#path-breadcrumb').show();
      }
    }
    window.pathAutoRender = pathAutoRender;
    pathAutoRender();
  })();
</script>

<div class='row column tree-holder' id='tree-holder'>
<div class='tree-content-holder' id='tree-content-holder'>
<div class='file_holder'>
<div class='file_title'>
<div class='mb-2 file_breadcrumb_wrapper' style='display: none;'>
<div class='tree-breadcrumb-wrapper d-flex pl-1 pb-1'>
<a data-direction="back" class="section repo-name" style="font-weight: bold" href="/gztzdy/01/tree/d">01
</a><div class='divider'>
/
</div>
<strong>
<a data-direction="back" data-path="live" class="section cblue" href="/gztzdy/01/tree/d/live">live
</a></strong>
<div class='divider'>
/
</div>
<strong>
<a data-direction="back" data-path="live/py" class="section cblue" href="/gztzdy/01/tree/d/live/py">py
</a></strong>
<div class='divider'>
/
</div>
<strong>
yangshipin.py
</strong>
</div>
<div class='file_title_divider'></div>
</div>
<div class='blob-header-title'>
<div class='blob-description'>
<i class="iconfont icon-file"></i>
<span class='file_name' title='yangshipin.py'>
yangshipin.py
</span>
<small>19.62 KB</small>
</div>
<div class='options'><div class='ui mini buttons basic'>
<textarea name="blob_raw" id="blob_raw" style="display:none;">
# -*- coding: utf-8 -*-&#x000A;# 央视频直播 Py 源（龙直播 play/channels + 影视 class Spider 双接口）&#x000A;# 目标站 https://www.yangshipin.cn/tv/home&#x000A;#&#x000A;# 机制（2027-01-01 实测）:&#x000A;#   频道表: 官网 capi.yangshipin.cn 导航/页面接口（protobuf）现拉为&#x000A;#     66 台: 央视21（含CCTV4K/8K/16-4K）+CGTN6+付费剧场类13+卫视26。&#x000A;#     甘肃/宁夏/青海/山西/陕西/内蒙古/西藏等卫视官网电视页没有，未进表。&#x000A;#     频道 pid/cnlid 写死下表（官网改版再更新）。&#x000A;#   取流不用网页播放器那条: player-api get_live_info 回的 _web 分片&#x000A;#     I 帧自定义加密，普通播放器灰屏（ffmpeg 实测满屏解码错、抽帧灰屏），&#x000A;#     网页靠 wasm 解密。改走央视频 App 通道 bkliveinfo.ysp.cctv.cn&#x000A;#     （cKey TEA 签名现算），回 bkoutlivecloud-cdn 的 m3u8 分片干净未加密&#x000A;#     （无 EXT-X-KEY，抽帧画面正常）。&#x000A;#   清晰度: defn=fhd 实测 CCTV1/湖南卫视/CGTN/CETV1/吉林卫视&#x000A;#     H.264 1920x1080；shd=720P，hd=540P；CCTV4K/CCTV8K 名义4K/8K，&#x000A;#     fhd/uhd/4k 档实际都是1080；付费剧场类（风云剧场等13台含卫生健康，&#x000A;#     官网标VIP）未登录也能取，shd 720P。&#x000A;#     CCTV16-4K 沙箱海外出口回地区版权不能播，手机国内直连为准。&#x000A;#   403 病根（2027-01-01 手机日志+电信代理实测）: bk 响应带&#x000A;#     http_header{UID, User-Agent:qqlive}，CDN 认 UID 头——不带时&#x000A;#     列表首拉200、分片和列表重拉全403（ali 播一片约6秒后403，&#x000A;#     dtocnc 分片直接403）；带 UID 后 ali 列表重拉/分片全200。&#x000A;#     play 必须把 http_header 原样回给播放器。vkey 有效期&#x000A;#     vkey_renew_interval=14400 秒（4小时），点台现取够用。&#x000A;#     token 绑取流出口 IP：带链行播放须走同一条链（播放器已保证），&#x000A;#     直连行手机同 IP 没问题。&#x000A;#   2027-01-01 01:45 手机再报全403: bk 按出口给不同 CDN 域名，国内&#x000A;#     出口回 hlsliveali/live-dtocnc 裸域名（无签名路径）带 UID 也403，&#x000A;#     海外出口回 outlivecloud/bkoutlivecloud 带签名路径无头也200。&#x000A;#     修法: play 现取后逐条自测（列表+首分片带 header 拉，同出口），&#x000A;#     bk/签名域名排前，选第一条真200的回播放器；全挂报错带各线状态码。&#x000A;#     体育台可能有地区版权门，国内直连为准。&#x000A;#   2027-01-01 02:05 定层: 签名路径段就是 bk 响应里的 vkey 本身。&#x000A;#     国内 bk 只回裸域名裸路径(403), 但响应带 vkey, py 自己拼&#x000A;#     https://&lt;CDN域名&gt;/&lt;vkey&gt;/&lt;cnlid&gt;.m3u8 签名线, 六个 CDN 域名&#x000A;#     (ali/dtocnc/outlivecloud 各 bk+非bk) 沙箱实测签名线200、&#x000A;#     裸路径403。play 候选=自拼签名线(原域名优先+六域名互换)&#x000A;#     自测选线, 裸线降最后兜底。网页爬不行: 网页播放器那条流&#x000A;#     I 帧自定义加密靠 wasm 解, 爬下来普通播放器灰屏, 只能走&#x000A;#     App bk 通道这条未加密线。&#x000A;#   2027-01-01 01:52 手机自测全400: 不是自测写坏。播放器给&#x000A;#     requests 打了 Java 兜底补丁（403/429 等触发 OkHttp 重拉,&#x000A;#     取状态码小者）: CDN 真回403, Java 兜底回400, 400&lt;403&#x000A;#     被取小盖成400。两 py 自测改 urllib 直拉拿真状态码;&#x000A;#     央视频 fhd 全挂再试 shd/hd。官网 tv/home 沙箱200未改版,&#x000A;#     网页播不了多半出口被限/网页流加密, 非整站下线。&#x000A;# 用法（龙直播名单行，py 放 live/py/，大陆直连不用链）:&#x000A;#   CCTV1,py://yangshipin.py?id=cctv1|EXO硬解&#x000A;#   参数 defn 可选: fhd(默认1080) / shd(720) / hd(540)，付费台默认 shd&#x000A;#   2027-01-01 02:21 手机: 多数出画但慢(1-4秒), 云南/贵州/河北&#x000A;#     自测过后 EXO 403。曾改候选4并发并行强自测(列表+重拉+&#x000A;#     首末分片), 02:25 手机日志全台签名线全403: 并行强自测&#x000A;#     把出口锤封了(每点一台=8候选×4请求×3档, CDN 按出口限流)。&#x000A;#   2027-01-01 02:27 改回克制版: 去掉全部自测和 shd/hd 降档重试,&#x000A;#     每点一台只打一次 bk, 只拼一条签名线直接回播放器——域名用&#x000A;#     上次胜出的 best_host(缓存文件里有才用), 没有用&#x000A;#     outlivecloud-cdn.ysp.cctv.cn(02:21 CCTV1/江苏卫视该域名&#x000A;#     出画)。出口已被封时换上也不会立刻好: 等封解(别反复切台&#x000A;#     试, 越试封越久), 或换网络出口再点; 解封后单线直回,&#x000A;#     不再有自测请求锤 CDN。&#x000A;import os, sys, time, json, re, struct, base64, uuid&#x000A;from urllib.parse import parse_qs, urlencode&#x000A;sys.path.append(&#39;..&#39;)&#x000A;try:&#x000A;    from base.spider import Spider as BaseSpider&#x000A;except Exception:&#x000A;    class BaseSpider:&#x000A;        def __init__(self): pass&#x000A;&#x000A;# (slug, 台名, cnlid, pid, defn, 分组)&#x000A;CHANNELS = [&#x000A;    (&#39;cctv1&#39;, &#39;CCTV1&#39;, &#39;2024078201&#39;, &#39;600001859&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cctv2&#39;, &#39;CCTV2&#39;, &#39;2024075401&#39;, &#39;600001800&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cctv3&#39;, &#39;CCTV3&#39;, &#39;2024068501&#39;, &#39;600001801&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cctv4&#39;, &#39;CCTV4&#39;, &#39;2029797101&#39;, &#39;600001814&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cctv5&#39;, &#39;CCTV5&#39;, &#39;2024078401&#39;, &#39;600001818&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cctv5plus&#39;, &#39;CCTV5+&#39;, &#39;2024078001&#39;, &#39;600001817&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cctv6&#39;, &#39;CCTV6&#39;, &#39;2030868901&#39;, &#39;600001802&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cctv7&#39;, &#39;CCTV7&#39;, &#39;2024072001&#39;, &#39;600004092&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cctv8&#39;, &#39;CCTV8&#39;, &#39;2029793001&#39;, &#39;600001803&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cctv9&#39;, &#39;CCTV9&#39;, &#39;2024078601&#39;, &#39;600004078&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cctv10&#39;, &#39;CCTV10&#39;, &#39;2024078701&#39;, &#39;600001805&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cctv11&#39;, &#39;CCTV11&#39;, &#39;2027248701&#39;, &#39;600001806&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cctv12&#39;, &#39;CCTV12&#39;, &#39;2027248801&#39;, &#39;600001807&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cctv13&#39;, &#39;CCTV13&#39;, &#39;2029797201&#39;, &#39;600001811&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cctv14&#39;, &#39;CCTV14&#39;, &#39;2027248901&#39;, &#39;600001809&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cctv15&#39;, &#39;CCTV15&#39;, &#39;2027249001&#39;, &#39;600001815&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cctv16&#39;, &#39;CCTV16&#39;, &#39;2027249101&#39;, &#39;600098637&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cctv164k&#39;, &#39;CCTV164K&#39;, &#39;2027249301&#39;, &#39;600099502&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cctv17&#39;, &#39;CCTV17&#39;, &#39;2027249401&#39;, &#39;600001810&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cctv4k&#39;, &#39;CCTV4K&#39;, &#39;2029810301&#39;, &#39;600002264&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cctv8k&#39;, &#39;CCTV8K&#39;, &#39;2026774101&#39;, &#39;600156816&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cgtn&#39;, &#39;CGTN&#39;, &#39;2024181701&#39;, &#39;600014550&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cgtnfr&#39;, &#39;CGTN法语&#39;, &#39;2024181801&#39;, &#39;600084704&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cgtnru&#39;, &#39;CGTN俄语&#39;, &#39;2024181901&#39;, &#39;600084758&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cgtnar&#39;, &#39;CGTN阿拉伯语&#39;, &#39;2024182001&#39;, &#39;600084782&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cgtnes&#39;, &#39;CGTN西班牙语&#39;, &#39;2024182101&#39;, &#39;600084744&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;cgtndoc&#39;, &#39;CGTN纪录&#39;, &#39;2024182301&#39;, &#39;600084781&#39;, &#39;fhd&#39;, &#39;央视&#39;),&#x000A;    (&#39;bjws&#39;, &#39;北京卫视&#39;, &#39;2024052703&#39;, &#39;600002309&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;jsws&#39;, &#39;江苏卫视&#39;, &#39;2024171103&#39;, &#39;600002521&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;dfws&#39;, &#39;东方卫视&#39;, &#39;2024054503&#39;, &#39;600002483&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;zjws&#39;, &#39;浙江卫视&#39;, &#39;2024054703&#39;, &#39;600002520&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;hnws&#39;, &#39;湖南卫视&#39;, &#39;2024054803&#39;, &#39;600002475&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;hbws&#39;, &#39;湖北卫视&#39;, &#39;2024171203&#39;, &#39;600002508&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;gdws&#39;, &#39;广东卫视&#39;, &#39;2024060903&#39;, &#39;600002485&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;gxws&#39;, &#39;广西卫视&#39;, &#39;2024060703&#39;, &#39;600002509&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;jlws&#39;, &#39;吉林卫视&#39;, &#39;2051219401&#39;, &#39;610007058&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;hljws&#39;, &#39;黑龙江卫视&#39;, &#39;2029797003&#39;, &#39;600002498&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;hainanws&#39;, &#39;海南卫视&#39;, &#39;2024055603&#39;, &#39;600002506&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;cqws&#39;, &#39;重庆卫视&#39;, &#39;2024061103&#39;, &#39;600002531&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;szws&#39;, &#39;深圳卫视&#39;, &#39;2024061303&#39;, &#39;600002481&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;scws&#39;, &#39;四川卫视&#39;, &#39;2024061403&#39;, &#39;600002516&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;henanws&#39;, &#39;河南卫视&#39;, &#39;2029797303&#39;, &#39;600002525&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;dnws&#39;, &#39;东南卫视&#39;, &#39;2024061503&#39;, &#39;600002484&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;ynws&#39;, &#39;云南卫视&#39;, &#39;2051121303&#39;, &#39;600190402&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;gzws&#39;, &#39;贵州卫视&#39;, &#39;2024061603&#39;, &#39;600002490&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;jxws&#39;, &#39;江西卫视&#39;, &#39;2024061703&#39;, &#39;600002503&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;lnws&#39;, &#39;辽宁卫视&#39;, &#39;2024171303&#39;, &#39;600002505&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;ahws&#39;, &#39;安徽卫视&#39;, &#39;2024171403&#39;, &#39;600002532&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;hebws&#39;, &#39;河北卫视&#39;, &#39;2024171503&#39;, &#39;600002493&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;sdws&#39;, &#39;山东卫视&#39;, &#39;2029787903&#39;, &#39;600002513&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;tjws&#39;, &#39;天津卫视&#39;, &#39;2019927003&#39;, &#39;600152137&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;xjws&#39;, &#39;新疆卫视&#39;, &#39;2050898603&#39;, &#39;600152138&#39;, &#39;fhd&#39;, &#39;卫视&#39;),&#x000A;    (&#39;fyjc&#39;, &#39;风云剧场&#39;, &#39;2025637103&#39;, &#39;600099658&#39;, &#39;shd&#39;, &#39;其他&#39;),&#x000A;    (&#39;dyjc&#39;, &#39;第一剧场&#39;, &#39;2026874203&#39;, &#39;600099655&#39;, &#39;shd&#39;, &#39;其他&#39;),&#x000A;    (&#39;hjjc&#39;, &#39;怀旧剧场&#39;, &#39;2026874303&#39;, &#39;600099620&#39;, &#39;shd&#39;, &#39;其他&#39;),&#x000A;    (&#39;sjdl&#39;, &#39;世界地理&#39;, &#39;2026874403&#39;, &#39;600099637&#39;, &#39;shd&#39;, &#39;其他&#39;),&#x000A;    (&#39;fyyy&#39;, &#39;风云音乐&#39;, &#39;2026874503&#39;, &#39;600099660&#39;, &#39;shd&#39;, &#39;其他&#39;),&#x000A;    (&#39;bqkj&#39;, &#39;兵器科技&#39;, &#39;2026874603&#39;, &#39;600099649&#39;, &#39;shd&#39;, &#39;其他&#39;),&#x000A;    (&#39;fyzq&#39;, &#39;风云足球&#39;, &#39;2026966203&#39;, &#39;600099636&#39;, &#39;shd&#39;, &#39;其他&#39;),&#x000A;    (&#39;golf&#39;, &#39;高尔夫网球&#39;, &#39;2026874703&#39;, &#39;600099659&#39;, &#39;shd&#39;, &#39;其他&#39;),&#x000A;    (&#39;nxss&#39;, &#39;女性时尚&#39;, &#39;2026874803&#39;, &#39;600099650&#39;, &#39;shd&#39;, &#39;其他&#39;),&#x000A;    (&#39;whjp&#39;, &#39;央视文化精品&#39;, &#39;2026874903&#39;, &#39;600099653&#39;, &#39;shd&#39;, &#39;其他&#39;),&#x000A;    (&#39;tq&#39;, &#39;央视台球&#39;, &#39;2026875003&#39;, &#39;600099652&#39;, &#39;shd&#39;, &#39;其他&#39;),&#x000A;    (&#39;dszn&#39;, &#39;电视指南&#39;, &#39;2026875103&#39;, &#39;600099656&#39;, &#39;shd&#39;, &#39;其他&#39;),&#x000A;    (&#39;wsjk&#39;, &#39;卫生健康&#39;, &#39;2025637003&#39;, &#39;600099651&#39;, &#39;shd&#39;, &#39;其他&#39;),&#x000A;    (&#39;cetv1&#39;, &#39;CETV1&#39;, &#39;2022823801&#39;, &#39;600171827&#39;, &#39;fhd&#39;, &#39;其他&#39;),&#x000A;]&#x000A;CHAN = {c[0]: c for c in CHANNELS}&#x000A;&#x000A;_CK_PLATFORM = 4330403&#x000A;_CK_APPVER = &#39;V8.22.1035.3031&#39;&#x000A;_CK_TEA = bytes.fromhex(&#39;59b2f7cf725ef43c34fdd7c123411ed3&#39;)&#x000A;_CK_GTEA = bytes.fromhex(&#39;110DBEC10C23E7D2E56A1CAD6914EF1B&#39;)&#x000A;_CK_XOR = bytes([0x84, 0x2e, 0xed, 0x08, 0xf0, 0x66, 0xe6, 0xea, 0x48,&#x000A;                 0xb4, 0xca, 0xa9, 0x91, 0xed, 0x6f, 0xf3])&#x000A;_CK_GXOR = bytes([0xb3, 0xc9, 0x53, 0xa0, 0x69, 0x13, 0xad, 0x4d])&#x000A;&#x000A;&#x000A;def _u32(v):&#x000A;    return v &amp; 0xFFFFFFFF&#x000A;&#x000A;&#x000A;def _tea_blk(blk, key):&#x000A;    y, z = struct.unpack(&#39;&gt;2I&#39;, blk)&#x000A;    k = struct.unpack(&#39;&gt;4I&#39;, key)&#x000A;    s = 0&#x000A;    for _ in range(16):&#x000A;        s = _u32(s + 0x9e3779b9)&#x000A;        y = _u32(y + _u32(_u32(_u32(z &lt;&lt; 4) + k[0]) ^ _u32(z + s)&#x000A;                          ^ _u32((z &gt;&gt; 5) + k[1])))&#x000A;        z = _u32(z + _u32(_u32(_u32(y &lt;&lt; 4) + k[2]) ^ _u32(y + s)&#x000A;                          ^ _u32((y &gt;&gt; 5) + k[3])))&#x000A;    return struct.pack(&#39;&gt;2I&#39;, y, z)&#x000A;&#x000A;&#x000A;def _cksum(buf):&#x000A;    v = 0&#x000A;    for b in buf:&#x000A;        v = (0x83 * v + b) &amp; 0x7fffffff&#x000A;    return v&#x000A;&#x000A;&#x000A;def _tea_pkt(data, key):&#x000A;    pad = (8 - ((len(data) + 10) % 8)) % 8&#x000A;    plain = (bytes([(os.urandom(1)[0] &amp; 0xf8) | pad]) + os.urandom(pad)&#x000A;             + os.urandom(2) + data + bytes(7))&#x000A;    out, pp, pc = b&#39;&#39;, bytes(8), bytes(8)&#x000A;    for off in range(0, len(plain), 8):&#x000A;        mixed = bytes(a ^ b for a, b in zip(plain[off:off + 8], pc))&#x000A;        enc = _tea_blk(mixed, key)&#x000A;        cipher = bytes(a ^ b for a, b in zip(enc, pp))&#x000A;        out += cipher&#x000A;        pp, pc = mixed, cipher&#x000A;    return out&#x000A;&#x000A;&#x000A;def _lp(s):&#x000A;    d = s.encode() if isinstance(s, str) else s&#x000A;    return struct.pack(&#39;&gt;H&#39;, len(d)) + d&#x000A;&#x000A;&#x000A;def _ck_guard(ts, guid):&#x000A;    def tail(v):&#x000A;        t = str(v)&#x000A;        return t[-5:] if len(t) &gt;= 5 else &#39;&#39;&#x000A;    body = (struct.pack(&#39;&gt;I&#39;, ts) + _lp(tail(guid)) + _lp(tail(&#39;null&#39;))&#x000A;            + _lp(tail(&#39;null&#39;)) + _lp(&#39;-1&#39;))&#x000A;    plain = _lp(body)&#x000A;    enc = _tea_pkt(plain, _CK_GTEA) + struct.pack(&#39;&gt;I&#39;, _cksum(plain))&#x000A;    enc = bytes(a ^ _CK_GXOR[i &amp; 7] for i, a in enumerate(enc))&#x000A;    return enc.hex().upper()&#x000A;&#x000A;&#x000A;def _ckey(channel_id):&#x000A;    ts = int(time.time())&#x000A;    guid = os.urandom(16).hex()&#x000A;    guard = _ck_guard(ts, guid)&#x000A;    uid = os.urandom(4).hex().upper()&#x000A;    body = (bytes.fromhex(&#39;0000004200000004000004d2&#39;)&#x000A;            + struct.pack(&#39;&gt;I&#39;, _CK_PLATFORM)&#x000A;            + struct.pack(&#39;&gt;I&#39;, 0) + struct.pack(&#39;&gt;I&#39;, ts) + _lp(&#39;dcgh&#39;)&#x000A;            + _lp(&#39;_zj1A5Gh6QYcxWjIUGos2w==&#39;) + _lp(_CK_APPVER)&#x000A;            + _lp(str(channel_id)) + _lp(guid)&#x000A;            + struct.pack(&#39;&gt;I&#39;, 1) + struct.pack(&#39;&gt;I&#39;, 1) + _lp(uid)&#x000A;            + _lp(&#39;nil&#39;) + _lp(&#39;57eab0c4-2c58-44c6-8ae9-dd2757525dc5&#39;)&#x000A;            + _lp(&#39;nil&#39;) + _lp(&#39;v0.1.000&#39;)&#x000A;            + _lp(&#39;com.cctv.yangshipin.app.iphone&#39;)&#x000A;            + _lp(str(_CK_PLATFORM)) + _lp(&#39;ex_json_bus&#39;)&#x000A;            + _lp(&#39;ex_json_vs&#39;) + _lp(guard))&#x000A;    pkt = bytearray(struct.pack(&#39;&gt;H&#39;, len(body)) + body)&#x000A;    pkt[18:22] = struct.pack(&#39;&gt;I&#39;, _cksum(bytes(pkt)))&#x000A;    pkt = bytes(pkt)&#x000A;    enc = _tea_pkt(pkt, _CK_TEA) + struct.pack(&#39;&gt;I&#39;, _cksum(pkt))&#x000A;    enc = bytes(a ^ _CK_XOR[i &amp; 15] for i, a in enumerate(enc))&#x000A;    b64 = (base64.b64encode(enc).decode()&#x000A;           .replace(&#39;+&#39;, &#39;_&#39;).replace(&#39;/&#39;, &#39;-&#39;).rstrip(&#39;=&#39;))&#x000A;    return {&#39;cKey&#39;: &#39;--01&#39; + b64, &#39;guid&#39;: guid, &#39;ts&#39;: ts,&#x000A;            &#39;flowId&#39;: &#39;%s_%d&#39; % (uuid.uuid4().hex.upper(), _CK_PLATFORM)}&#x000A;&#x000A;&#x000A;def _proxies():&#x000A;    for k in (&#39;https_proxy&#39;, &#39;HTTPS_PROXY&#39;, &#39;http_proxy&#39;, &#39;HTTP_PROXY&#39;,&#x000A;              &#39;all_proxy&#39;):&#x000A;        v = os.environ.get(k)&#x000A;        if v:&#x000A;            return {&#39;http&#39;: v, &#39;https&#39;: v}&#x000A;    for p in (&#39;files/site_proxy.txt&#39;, &#39;site_proxy.txt&#39;,&#x000A;              &#39;/data/data/com.fongmi.android.tv/files/site_proxy.txt&#39;):&#x000A;        try:&#x000A;            v = open(p).read().strip()&#x000A;            if v:&#x000A;                return {&#39;http&#39;: v, &#39;https&#39;: v}&#x000A;        except Exception:&#x000A;            pass&#x000A;    return None&#x000A;&#x000A;&#x000A;def _get(url, headers, timeout=8):&#x000A;    try:&#x000A;        import requests&#x000A;        r = requests.get(url, headers=headers, proxies=_proxies(),&#x000A;                         timeout=timeout)&#x000A;        return r.status_code, r.text&#x000A;    except ImportError:&#x000A;        pass&#x000A;    import urllib.request, urllib.error&#x000A;    req = urllib.request.Request(url, headers=headers)&#x000A;    px = _proxies()&#x000A;    opener = (urllib.request.build_opener(urllib.request.ProxyHandler(px))&#x000A;              if px else urllib.request.build_opener())&#x000A;    try:&#x000A;        with opener.open(req, timeout=timeout) as resp:&#x000A;            return resp.status, resp.read().decode(&#39;utf-8&#39;, &#39;ignore&#39;)&#x000A;    except urllib.error.HTTPError as e:&#x000A;        return e.code, e.read().decode(&#39;utf-8&#39;, &#39;ignore&#39;)&#x000A;&#x000A;&#x000A;_BK_H264 = base64.b64encode(b&#39;H(30:1080,60:1080|30:1080,60:1080)&#39;).decode()&#x000A;&#x000A;&#x000A;_CDN_HOSTS = (&#39;hlsliveali-cdn.ysp.cctv.cn&#39;,&#x000A;              &#39;bkhlsliveali-cdn.ysp.cctv.cn&#39;,&#x000A;              &#39;live-dtocnc-cdn.ysp.cctv.cn&#39;,&#x000A;              &#39;bklive-dtocnc-cdn.ysp.cctv.cn&#39;,&#x000A;              &#39;outlivecloud-cdn.ysp.cctv.cn&#39;,&#x000A;              &#39;bkoutlivecloud-cdn.ysp.cctv.cn&#39;)&#x000A;_DEFAULT_HOST = &#39;outlivecloud-cdn.ysp.cctv.cn&#39;&#x000A;&#x000A;&#x000A;def bk_playurl(cnlid, pid, defn=&#39;fhd&#39;, best_host=&#39;&#39;):&#x000A;    t = _ckey(cnlid)&#x000A;    q = urlencode({&#x000A;        &#39;atime&#39;: &#39;120&#39;, &#39;livepid&#39;: pid, &#39;cnlid&#39;: cnlid,&#x000A;        &#39;appVer&#39;: _CK_APPVER, &#39;app_version&#39;: &#39;300090&#39;, &#39;caplv&#39;: &#39;1&#39;,&#x000A;        &#39;cmd&#39;: &#39;2&#39;, &#39;defn&#39;: defn, &#39;device&#39;: &#39;iPhone&#39;, &#39;encryptVer&#39;: &#39;4.2&#39;,&#x000A;        &#39;getpreviewinfo&#39;: &#39;0&#39;, &#39;hevclv&#39;: &#39;0&#39;, &#39;lang&#39;: &#39;zh-Hans_CN&#39;,&#x000A;        &#39;livequeue&#39;: &#39;0&#39;, &#39;logintype&#39;: &#39;1&#39;, &#39;nettype&#39;: &#39;1&#39;,&#x000A;        &#39;newnettype&#39;: &#39;1&#39;, &#39;newplatform&#39;: str(_CK_PLATFORM),&#x000A;        &#39;platform&#39;: str(_CK_PLATFORM), &#39;sdtfrom&#39;: &#39;v3021&#39;, &#39;spacode&#39;: &#39;23&#39;,&#x000A;        &#39;spaudio&#39;: &#39;1&#39;, &#39;spdemuxer&#39;: &#39;6&#39;, &#39;spdrm&#39;: &#39;2&#39;,&#x000A;        &#39;spdynamicrange&#39;: &#39;1&#39;, &#39;spflv&#39;: &#39;1&#39;, &#39;spflvaudio&#39;: &#39;1&#39;,&#x000A;        &#39;sphdrfps&#39;: &#39;60&#39;, &#39;sphttps&#39;: &#39;1&#39;, &#39;spvcode&#39;: _BK_H264,&#x000A;        &#39;spvideo&#39;: &#39;4&#39;, &#39;stream&#39;: &#39;1&#39;, &#39;system&#39;: &#39;1&#39;, &#39;sysver&#39;: &#39;ios18.2.1&#39;,&#x000A;        &#39;uhd_flag&#39;: &#39;0&#39;, &#39;cKey&#39;: t[&#39;cKey&#39;], &#39;guid&#39;: t[&#39;guid&#39;],&#x000A;        &#39;fntick&#39;: str(t[&#39;ts&#39;]), &#39;flowid&#39;: t[&#39;flowId&#39;], &#39;playbacktime&#39;: &#39;0&#39;,&#x000A;    })&#x000A;    code, text = _get(&#39;https://bkliveinfo.ysp.cctv.cn/?&#39; + q,&#x000A;                      {&#39;User-Agent&#39;: &#39;qqlive&#39;,&#x000A;                       &#39;Accept&#39;: &#39;application/json&#39;})&#x000A;    if code &lt; 200 or code &gt;= 300:&#x000A;        raise Exception(&#39;bk HTTP %s&#39; % code)&#x000A;    p = json.loads(text)&#x000A;    if int(p.get(&#39;iretcode&#39;, -1)) != 0:&#x000A;        raise Exception(&#39;iretcode=%s %s&#39;&#x000A;                        % (p.get(&#39;iretcode&#39;), p.get(&#39;errinfo&#39;, &#39;&#39;)))&#x000A;    urls = []&#x000A;    if p.get(&#39;playurl&#39;):&#x000A;        urls.append(p[&#39;playurl&#39;])&#x000A;    bu = p.get(&#39;backurl_list&#39;) or p.get(&#39;backurlList&#39;) or p.get(&#39;backurl&#39;)&#x000A;    if isinstance(bu, list):&#x000A;        for it in bu:&#x000A;            urls.append(it if isinstance(it, str)&#x000A;                        else (it.get(&#39;url&#39;) or it.get(&#39;playurl&#39;) or &#39;&#39;))&#x000A;    elif isinstance(bu, str):&#x000A;        urls += [x for x in re.split(r&#39;[;,]&#39;, bu) if x.strip()]&#x000A;    urls = [u for u in dict.fromkeys(urls) if u and &#39;.cctv.&#39; in u]&#x000A;    if not urls:&#x000A;        raise Exception(&#39;no playurl&#39;)&#x000A;    # 只拼一条签名线直接回, 不自测: 签名路径段=vkey, 国内 bk 回&#x000A;    # 裸路径403, 插入 vkey 即签名线。域名用上次胜出的 best_host,&#x000A;    # 没有/不认用 outlivecloud。不再六域名互换生成候选逐条自测&#x000A;    # ——并行强自测把出口锤封全403(02:25 手机日志)。&#x000A;    vkey = str(p.get(&#39;vkey&#39;) or &#39;&#39;).strip(&#39;/&#39;)&#x000A;    url = urls[0]&#x000A;    if vkey:&#x000A;        from urllib.parse import urlparse&#x000A;        fname = &#39;&#39;&#x000A;        for u in urls:&#x000A;            parts = [x for x in urlparse(u).path.split(&#39;/&#39;) if x]&#x000A;            if parts and parts[-1].endswith(&#39;.m3u8&#39;):&#x000A;                fname = parts[-1]&#x000A;                break&#x000A;        if fname:&#x000A;            host = best_host if best_host in _CDN_HOSTS else _DEFAULT_HOST&#x000A;            url = &#39;https://%s/%s/%s&#39; % (host, vkey, fname)&#x000A;    # CDN 认 bk 回的 http_header（UID+qqlive），不带分片/重拉403&#x000A;    hdr = p.get(&#39;http_header&#39;) or {}&#x000A;    header = {str(k): str(v) for k, v in hdr.items() if v}&#x000A;    header.setdefault(&#39;User-Agent&#39;, &#39;qqlive&#39;)&#x000A;    return url, header&#x000A;&#x000A;&#x000A;_CACHE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),&#x000A;                           &#39;yangshipin_cache.json&#39;)&#x000A;&#x000A;&#x000A;def _best_host():&#x000A;    # 只读旧版缓存里上次胜出的域名, 不写缓存、不自测&#x000A;    try:&#x000A;        return json.load(open(_CACHE_FILE)).get(&#39;best_host&#39;, &#39;&#39;) or &#39;&#39;&#x000A;    except Exception:&#x000A;        return &#39;&#39;&#x000A;&#x000A;&#x000A;def play(params):&#x000A;    q = parse_qs(params or &#39;&#39;)&#x000A;    slug = (q.get(&#39;id&#39;) or [&#39;cctv1&#39;])[0].strip().lower()&#x000A;    c = CHAN.get(slug)&#x000A;    if not c:&#x000A;        raise Exception(&#39;不支持的频道 &#39; + slug)&#x000A;    defn = (q.get(&#39;defn&#39;) or [c[4]])[0].strip().lower()&#x000A;    # 一次 bk, 一条签名线直回。不自测、不降档重试: 出口被封时&#x000A;    # 播放器拉列表会403, 等封解/换出口, 别反复切台锤 CDN。&#x000A;    try:&#x000A;        url, header = bk_playurl(c[2], c[3], defn, _best_host())&#x000A;    except Exception as e:&#x000A;        raise Exception(&#39;央视频取流失败 %s: %s&#39; % (c[1], e))&#x000A;    return {&#39;url&#39;: url, &#39;header&#39;: header}&#x000A;&#x000A;&#x000A;def channels():&#x000A;    return [{&#39;name&#39;: c[1], &#39;params&#39;: &#39;id=&#39; + c[0]} for c in CHANNELS]&#x000A;&#x000A;&#x000A;class Spider(BaseSpider):&#x000A;    def getName(self):&#x000A;        return &#39;央视频&#39;&#x000A;&#x000A;    def init(self, extend=&#39;&#39;):&#x000A;        pass&#x000A;&#x000A;    def homeContent(self, filter):&#x000A;        return {&#39;class&#39;: [{&#39;type_id&#39;: g, &#39;type_name&#39;: g}&#x000A;                          for g in (&#39;央视&#39;, &#39;卫视&#39;, &#39;其他&#39;)], &#39;list&#39;: []}&#x000A;&#x000A;    def categoryContent(self, tid, pg, filter, extend):&#x000A;        vods = [{&#39;vod_id&#39;: c[0], &#39;vod_name&#39;: c[1], &#39;vod_pic&#39;: &#39;&#39;,&#x000A;                 &#39;vod_remarks&#39;: &#39;直播&#39;}&#x000A;                for c in CHANNELS if c[5] == tid]&#x000A;        return {&#39;list&#39;: vods, &#39;page&#39;: 1, &#39;pagecount&#39;: 1,&#x000A;                &#39;limit&#39;: len(vods), &#39;total&#39;: len(vods)}&#x000A;&#x000A;    def detailContent(self, ids):&#x000A;        c = CHAN.get(ids[0])&#x000A;        name = c[1] if c else ids[0]&#x000A;        return {&#39;list&#39;: [{&#39;vod_id&#39;: ids[0], &#39;vod_name&#39;: name,&#x000A;                          &#39;vod_play_from&#39;: &#39;央视频&#39;,&#x000A;                          &#39;vod_play_url&#39;: name + &#39;$&#39; + ids[0]}]}&#x000A;&#x000A;    def searchContent(self, key, quick, pg=&#39;1&#39;):&#x000A;        return {&#39;list&#39;: [{&#39;vod_id&#39;: c[0], &#39;vod_name&#39;: c[1]}&#x000A;                         for c in CHANNELS if key.lower() in c[1].lower()]}&#x000A;&#x000A;    def playerContent(self, flag, id, vipFlags):&#x000A;        r = play(&#39;id=&#39; + id)&#x000A;        return {&#39;parse&#39;: 0, &#39;jx&#39;: 0, &#39;playUrl&#39;: &#39;&#39;, &#39;url&#39;: r[&#39;url&#39;],&#x000A;                &#39;header&#39;: r[&#39;header&#39;]}&#x000A;&#x000A;    def liveContent(self, url):&#x000A;        return &#39;&#39;&#x000A;&#x000A;    def isVideoFormat(self, url):&#x000A;        pass&#x000A;&#x000A;    def manualVideoCheck(self):&#x000A;        pass&#x000A;&#x000A;    def localProxy(self, param):&#x000A;        pass&#x000A;&#x000A;    def destroy(self):&#x000A;        pass&#x000A;</textarea>
<a class="ui button" id="copy-text" href="#">一键复制</a>
<a class="ui button edit-blob" title="只有登陆后才可以编辑" href="/gztzdy/01/edit/d/live/py/yangshipin.py">编辑</a>
<a class="ui button edit-raw" target="_blank" href="https://gitee.com/gztzdy/01/raw/d/live/py/yangshipin.py">原始数据</a>
<a class="ui button edit-blame" href="/gztzdy/01/blame/d/live/py/yangshipin.py">按行查看</a>
<a class="ui button edit-history" href="/gztzdy/01/commits/d/live/py/yangshipin.py">历史</a>
</div>
<script>
  window.gon.aiCodeParams = {
    // pathWithNamespace: `gztzdy/01`,
    // fileName: `live/py/yangshipin.py`,
    // id: `6864748ed89f5fb0726cf9c446860d03c77b4b23`,
    // timeStamp: `1798765612`,
    // sign: `chvVxbk19sS8tw9jdDMkqb1u5vpXSdykyWX4105RgqT+q9tCpupNjdaY/LuB64pIy46gnoZOyZitDWhJcFaJfZ7huwd6BQm4I3w7LtziWfFUiJ/O3L1d6/xzHsIuPQHp`,
    blob:  $("#blob_raw").val(),
    type: "code",
    user: ``,
  }
  
  window.gon.blobName = `"yangshipin.py"`
  $('.js-code-parsing').dropdown({
    on: 'hover',
    action: 'hide',
    onHide: function () {
    },
    onShow: function () {
    }
  });
  $(".ai-code-dropdown-box").find('.item').on("click", function (e) {
    window.jqxhr && window.jqxhr.abort();
    window.aiLoadingTimer && clearTimeout(window.aiLoadingTimer);
    aiReqLoading = false
  
    window.Gitee.setFullscreen(true);
    $(".side-toolbar").hide();
    var $siteContent = $(".site-content");
    // 获取最小高度
    var minHeight = parseInt($siteContent.css("min-height"));
    // 获取当前高度
    var currentHeight = parseInt($siteContent.height());
    if (minHeight + 1 > currentHeight) {
      $("#code-parsing").css("height", currentHeight);
    }
  
    $("#git-project-container").addClass('git-transition-width');
    $("#project-wrapper").css("marginTop", "-24px");
    //$("#git-project-container").removeClass("sixteen wide column");
    //$("#git-project-container").addClass("twelve wide column");
    if(!$("#code-parsing").hasClass("code-parsing-box")){
      $("#git-project-container").attr("style", "width: 75% !important;");
      $('.git-project-content-wrapper').find('#sixteen').attr("style", "width: 75% !important;");
      $('.right-wrapper').attr("style", "width: 75% !important;");
      $('.project-conter-container').attr("style", "width: 75% !important;");
    }
    $("#git-footer-main").css("margin-top", "14px");
    $("#code-parsing").addClass("code-parsing-box");
    // 当详情页宽度不够存放文件树时候隐藏
    var containerWidth = $("#project-wrapper").width();
    if (containerWidth < 1450) {
      $('.project-left-side-contaner').hide();
      $('#file-iconify-wrapper').removeClass('hide')
    }
  
    $(".code-parsing-content").hide();
    $(".skeleton").show();
    $(".ai_code_btns_simple").hide();
  
    $("#code-parsing").find(".markdown-body").innerHTML='';
  
    aiCodeType = $(this).data("value");
    aiSubTitle = $(this).data("text");
    handleAiReqInit()
  });
</script>
<script>
  "use strict";
  try {
    if((gon.wait_fork!=undefined && gon.wait_fork==true) || (gon.wait_fetch!=undefined && gon.wait_fetch==true)){
      $('.edit-blob').popup({content:"当前仓库正在后台处理中,暂时无法编辑", on: 'hover', delay: { show: 200, hide: 200 }});
      $('.edit-blob').click(function(e){
        e.preventDefault();
      })
    }
  
    var setUrl = function() {
      var params = window.location.search
      if (params==undefined || $.trim(params).length==0) return;
      $('span.options').children('.basic').find('a').each(function(index,ele){
        var origin_href = $(ele).attr('href');
        if (origin_href!="#" && origin_href.indexOf('?') == -1){
          $(ele).attr('href',origin_href+params);
        }
      });
    }
  
    setUrl();
  
    var clipboard = null,
        $btncopy  = $("#copy-text");
  
    clipboard = new Clipboard("#copy-text", {
      text: function(trigger) {
        return $("#blob_raw").val();
      }
    })
  
    clipboard.on('success', function(e) {
      $btncopy.popup('hide');
      $btncopy.popup('destroy');
      $btncopy.popup({content: '已复制', position: 'bottom center'});
      $btncopy.popup('show');
    })
  
    clipboard.on('error', function(e) {
      var giteeModal = new GiteeModalHelper({okText: '确定'});
      giteeModal.alert("一键复制", '复制失败，请手动复制');
    })
  
    $(function() {
      $btncopy.popup({
        content: '点击复制',
        position: 'bottom center'
      })
    })
  
  } catch (error) {
    console.log('blob/action error:' + error);
  }
  
  $(".disabled-edit-readonly").popup({
    content: "只读文件不可编辑",
    className: {
      popup: "ui popup",
    },
    position: "bottom center",
  });
  $(".disabled-edit-readonly, .disabled-edit-status").click(function () {
    return false;
  });
  $(".has_tooltip").popup({
    position: "top center",
  });
  window.onload = function() { window.Gitee.aiAssistant.checkAIAssistantExpire(); }
</script>
<style>
  .disabled-edit-readonly, .disabled-edit-status {
    background-color: #dcddde !important;
    color: rgba(0, 0, 0, 0.4) !important;
    opacity: 0.3 !important;
    background-image: none !important;
    -webkit-box-shadow: none !important;
            box-shadow: none !important;
    cursor: default !important; }
  
  .drawio-iframe-code-card {
    position: relative; }
    .drawio-iframe-code-card textarea {
      width: 100%;
      height: 140px;
      resize: none; }
    .drawio-iframe-code-card .icon-clone {
      position: absolute;
      right: 32px;
      bottom: 32px; }
    .drawio-iframe-code-card iframe {
      border-radius: 2px;
      border: 1px solid #DEDEDF; }
</style>
</div>
</div>
<div class='blob-header-title mt-1 ubblock_tip'>
</div>
<div class='contributor-description'><span class='recent-commit' style='margin-top: 0.7rem'>
<a class="commit-author-link  js-popover-card " data-username="gztzdy" href="/gztzdy">362213335</a>
<span>提交于</span>
<span class='timeago commit-date' title='2027-01-01 08:55 +08:00'>
2027-01-01 08:55 +08:00
</span>
.
<a href="/gztzdy/01/commit/42475ba3f671a6053d5f041e68d31ff8ad9d020f">add live/py/qq.</a>
</span>
</div>
</div>
<div class='clearfix'></div>
<div class='file_content code'>
<div class='lines white'>
<div class='line-numbers'><a href='#L1' id='L1'>1</a><a href='#L2' id='L2'>2</a><a href='#L3' id='L3'>3</a><a href='#L4' id='L4'>4</a><a href='#L5' id='L5'>5</a><a href='#L6' id='L6'>6</a><a href='#L7' id='L7'>7</a><a href='#L8' id='L8'>8</a><a href='#L9' id='L9'>9</a><a href='#L10' id='L10'>10</a><a href='#L11' id='L11'>11</a><a href='#L12' id='L12'>12</a><a href='#L13' id='L13'>13</a><a href='#L14' id='L14'>14</a><a href='#L15' id='L15'>15</a><a href='#L16' id='L16'>16</a><a href='#L17' id='L17'>17</a><a href='#L18' id='L18'>18</a><a href='#L19' id='L19'>19</a><a href='#L20' id='L20'>20</a><a href='#L21' id='L21'>21</a><a href='#L22' id='L22'>22</a><a href='#L23' id='L23'>23</a><a href='#L24' id='L24'>24</a><a href='#L25' id='L25'>25</a><a href='#L26' id='L26'>26</a><a href='#L27' id='L27'>27</a><a href='#L28' id='L28'>28</a><a href='#L29' id='L29'>29</a><a href='#L30' id='L30'>30</a><a href='#L31' id='L31'>31</a><a href='#L32' id='L32'>32</a><a href='#L33' id='L33'>33</a><a href='#L34' id='L34'>34</a><a href='#L35' id='L35'>35</a><a href='#L36' id='L36'>36</a><a href='#L37' id='L37'>37</a><a href='#L38' id='L38'>38</a><a href='#L39' id='L39'>39</a><a href='#L40' id='L40'>40</a><a href='#L41' id='L41'>41</a><a href='#L42' id='L42'>42</a><a href='#L43' id='L43'>43</a><a href='#L44' id='L44'>44</a><a href='#L45' id='L45'>45</a><a href='#L46' id='L46'>46</a><a href='#L47' id='L47'>47</a><a href='#L48' id='L48'>48</a><a href='#L49' id='L49'>49</a><a href='#L50' id='L50'>50</a><a href='#L51' id='L51'>51</a><a href='#L52' id='L52'>52</a><a href='#L53' id='L53'>53</a><a href='#L54' id='L54'>54</a><a href='#L55' id='L55'>55</a><a href='#L56' id='L56'>56</a><a href='#L57' id='L57'>57</a><a href='#L58' id='L58'>58</a><a href='#L59' id='L59'>59</a><a href='#L60' id='L60'>60</a><a href='#L61' id='L61'>61</a><a href='#L62' id='L62'>62</a><a href='#L63' id='L63'>63</a><a href='#L64' id='L64'>64</a><a href='#L65' id='L65'>65</a><a href='#L66' id='L66'>66</a><a href='#L67' id='L67'>67</a><a href='#L68' id='L68'>68</a><a href='#L69' id='L69'>69</a><a href='#L70' id='L70'>70</a><a href='#L71' id='L71'>71</a><a href='#L72' id='L72'>72</a><a href='#L73' id='L73'>73</a><a href='#L74' id='L74'>74</a><a href='#L75' id='L75'>75</a><a href='#L76' id='L76'>76</a><a href='#L77' id='L77'>77</a><a href='#L78' id='L78'>78</a><a href='#L79' id='L79'>79</a><a href='#L80' id='L80'>80</a><a href='#L81' id='L81'>81</a><a href='#L82' id='L82'>82</a><a href='#L83' id='L83'>83</a><a href='#L84' id='L84'>84</a><a href='#L85' id='L85'>85</a><a href='#L86' id='L86'>86</a><a href='#L87' id='L87'>87</a><a href='#L88' id='L88'>88</a><a href='#L89' id='L89'>89</a><a href='#L90' id='L90'>90</a><a href='#L91' id='L91'>91</a><a href='#L92' id='L92'>92</a><a href='#L93' id='L93'>93</a><a href='#L94' id='L94'>94</a><a href='#L95' id='L95'>95</a><a href='#L96' id='L96'>96</a><a href='#L97' id='L97'>97</a><a href='#L98' id='L98'>98</a><a href='#L99' id='L99'>99</a><a href='#L100' id='L100'>100</a><a href='#L101' id='L101'>101</a><a href='#L102' id='L102'>102</a><a href='#L103' id='L103'>103</a><a href='#L104' id='L104'>104</a><a href='#L105' id='L105'>105</a><a href='#L106' id='L106'>106</a><a href='#L107' id='L107'>107</a><a href='#L108' id='L108'>108</a><a href='#L109' id='L109'>109</a><a href='#L110' id='L110'>110</a><a href='#L111' id='L111'>111</a><a href='#L112' id='L112'>112</a><a href='#L113' id='L113'>113</a><a href='#L114' id='L114'>114</a><a href='#L115' id='L115'>115</a><a href='#L116' id='L116'>116</a><a href='#L117' id='L117'>117</a><a href='#L118' id='L118'>118</a><a href='#L119' id='L119'>119</a><a href='#L120' id='L120'>120</a><a href='#L121' id='L121'>121</a><a href='#L122' id='L122'>122</a><a href='#L123' id='L123'>123</a><a href='#L124' id='L124'>124</a><a href='#L125' id='L125'>125</a><a href='#L126' id='L126'>126</a><a href='#L127' id='L127'>127</a><a href='#L128' id='L128'>128</a><a href='#L129' id='L129'>129</a><a href='#L130' id='L130'>130</a><a href='#L131' id='L131'>131</a><a href='#L132' id='L132'>132</a><a href='#L133' id='L133'>133</a><a href='#L134' id='L134'>134</a><a href='#L135' id='L135'>135</a><a href='#L136' id='L136'>136</a><a href='#L137' id='L137'>137</a><a href='#L138' id='L138'>138</a><a href='#L139' id='L139'>139</a><a href='#L140' id='L140'>140</a><a href='#L141' id='L141'>141</a><a href='#L142' id='L142'>142</a><a href='#L143' id='L143'>143</a><a href='#L144' id='L144'>144</a><a href='#L145' id='L145'>145</a><a href='#L146' id='L146'>146</a><a href='#L147' id='L147'>147</a><a href='#L148' id='L148'>148</a><a href='#L149' id='L149'>149</a><a href='#L150' id='L150'>150</a><a href='#L151' id='L151'>151</a><a href='#L152' id='L152'>152</a><a href='#L153' id='L153'>153</a><a href='#L154' id='L154'>154</a><a href='#L155' id='L155'>155</a><a href='#L156' id='L156'>156</a><a href='#L157' id='L157'>157</a><a href='#L158' id='L158'>158</a><a href='#L159' id='L159'>159</a><a href='#L160' id='L160'>160</a><a href='#L161' id='L161'>161</a><a href='#L162' id='L162'>162</a><a href='#L163' id='L163'>163</a><a href='#L164' id='L164'>164</a><a href='#L165' id='L165'>165</a><a href='#L166' id='L166'>166</a><a href='#L167' id='L167'>167</a><a href='#L168' id='L168'>168</a><a href='#L169' id='L169'>169</a><a href='#L170' id='L170'>170</a><a href='#L171' id='L171'>171</a><a href='#L172' id='L172'>172</a><a href='#L173' id='L173'>173</a><a href='#L174' id='L174'>174</a><a href='#L175' id='L175'>175</a><a href='#L176' id='L176'>176</a><a href='#L177' id='L177'>177</a><a href='#L178' id='L178'>178</a><a href='#L179' id='L179'>179</a><a href='#L180' id='L180'>180</a><a href='#L181' id='L181'>181</a><a href='#L182' id='L182'>182</a><a href='#L183' id='L183'>183</a><a href='#L184' id='L184'>184</a><a href='#L185' id='L185'>185</a><a href='#L186' id='L186'>186</a><a href='#L187' id='L187'>187</a><a href='#L188' id='L188'>188</a><a href='#L189' id='L189'>189</a><a href='#L190' id='L190'>190</a><a href='#L191' id='L191'>191</a><a href='#L192' id='L192'>192</a><a href='#L193' id='L193'>193</a><a href='#L194' id='L194'>194</a><a href='#L195' id='L195'>195</a><a href='#L196' id='L196'>196</a><a href='#L197' id='L197'>197</a><a href='#L198' id='L198'>198</a><a href='#L199' id='L199'>199</a><a href='#L200' id='L200'>200</a><a href='#L201' id='L201'>201</a><a href='#L202' id='L202'>202</a><a href='#L203' id='L203'>203</a><a href='#L204' id='L204'>204</a><a href='#L205' id='L205'>205</a><a href='#L206' id='L206'>206</a><a href='#L207' id='L207'>207</a><a href='#L208' id='L208'>208</a><a href='#L209' id='L209'>209</a><a href='#L210' id='L210'>210</a><a href='#L211' id='L211'>211</a><a href='#L212' id='L212'>212</a><a href='#L213' id='L213'>213</a><a href='#L214' id='L214'>214</a><a href='#L215' id='L215'>215</a><a href='#L216' id='L216'>216</a><a href='#L217' id='L217'>217</a><a href='#L218' id='L218'>218</a><a href='#L219' id='L219'>219</a><a href='#L220' id='L220'>220</a><a href='#L221' id='L221'>221</a><a href='#L222' id='L222'>222</a><a href='#L223' id='L223'>223</a><a href='#L224' id='L224'>224</a><a href='#L225' id='L225'>225</a><a href='#L226' id='L226'>226</a><a href='#L227' id='L227'>227</a><a href='#L228' id='L228'>228</a><a href='#L229' id='L229'>229</a><a href='#L230' id='L230'>230</a><a href='#L231' id='L231'>231</a><a href='#L232' id='L232'>232</a><a href='#L233' id='L233'>233</a><a href='#L234' id='L234'>234</a><a href='#L235' id='L235'>235</a><a href='#L236' id='L236'>236</a><a href='#L237' id='L237'>237</a><a href='#L238' id='L238'>238</a><a href='#L239' id='L239'>239</a><a href='#L240' id='L240'>240</a><a href='#L241' id='L241'>241</a><a href='#L242' id='L242'>242</a><a href='#L243' id='L243'>243</a><a href='#L244' id='L244'>244</a><a href='#L245' id='L245'>245</a><a href='#L246' id='L246'>246</a><a href='#L247' id='L247'>247</a><a href='#L248' id='L248'>248</a><a href='#L249' id='L249'>249</a><a href='#L250' id='L250'>250</a><a href='#L251' id='L251'>251</a><a href='#L252' id='L252'>252</a><a href='#L253' id='L253'>253</a><a href='#L254' id='L254'>254</a><a href='#L255' id='L255'>255</a><a href='#L256' id='L256'>256</a><a href='#L257' id='L257'>257</a><a href='#L258' id='L258'>258</a><a href='#L259' id='L259'>259</a><a href='#L260' id='L260'>260</a><a href='#L261' id='L261'>261</a><a href='#L262' id='L262'>262</a><a href='#L263' id='L263'>263</a><a href='#L264' id='L264'>264</a><a href='#L265' id='L265'>265</a><a href='#L266' id='L266'>266</a><a href='#L267' id='L267'>267</a><a href='#L268' id='L268'>268</a><a href='#L269' id='L269'>269</a><a href='#L270' id='L270'>270</a><a href='#L271' id='L271'>271</a><a href='#L272' id='L272'>272</a><a href='#L273' id='L273'>273</a><a href='#L274' id='L274'>274</a><a href='#L275' id='L275'>275</a><a href='#L276' id='L276'>276</a><a href='#L277' id='L277'>277</a><a href='#L278' id='L278'>278</a><a href='#L279' id='L279'>279</a><a href='#L280' id='L280'>280</a><a href='#L281' id='L281'>281</a><a href='#L282' id='L282'>282</a><a href='#L283' id='L283'>283</a><a href='#L284' id='L284'>284</a><a href='#L285' id='L285'>285</a><a href='#L286' id='L286'>286</a><a href='#L287' id='L287'>287</a><a href='#L288' id='L288'>288</a><a href='#L289' id='L289'>289</a><a href='#L290' id='L290'>290</a><a href='#L291' id='L291'>291</a><a href='#L292' id='L292'>292</a><a href='#L293' id='L293'>293</a><a href='#L294' id='L294'>294</a><a href='#L295' id='L295'>295</a><a href='#L296' id='L296'>296</a><a href='#L297' id='L297'>297</a><a href='#L298' id='L298'>298</a><a href='#L299' id='L299'>299</a><a href='#L300' id='L300'>300</a><a href='#L301' id='L301'>301</a><a href='#L302' id='L302'>302</a><a href='#L303' id='L303'>303</a><a href='#L304' id='L304'>304</a><a href='#L305' id='L305'>305</a><a href='#L306' id='L306'>306</a><a href='#L307' id='L307'>307</a><a href='#L308' id='L308'>308</a><a href='#L309' id='L309'>309</a><a href='#L310' id='L310'>310</a><a href='#L311' id='L311'>311</a><a href='#L312' id='L312'>312</a><a href='#L313' id='L313'>313</a><a href='#L314' id='L314'>314</a><a href='#L315' id='L315'>315</a><a href='#L316' id='L316'>316</a><a href='#L317' id='L317'>317</a><a href='#L318' id='L318'>318</a><a href='#L319' id='L319'>319</a><a href='#L320' id='L320'>320</a><a href='#L321' id='L321'>321</a><a href='#L322' id='L322'>322</a><a href='#L323' id='L323'>323</a><a href='#L324' id='L324'>324</a><a href='#L325' id='L325'>325</a><a href='#L326' id='L326'>326</a><a href='#L327' id='L327'>327</a><a href='#L328' id='L328'>328</a><a href='#L329' id='L329'>329</a><a href='#L330' id='L330'>330</a><a href='#L331' id='L331'>331</a><a href='#L332' id='L332'>332</a><a href='#L333' id='L333'>333</a><a href='#L334' id='L334'>334</a><a href='#L335' id='L335'>335</a><a href='#L336' id='L336'>336</a><a href='#L337' id='L337'>337</a><a href='#L338' id='L338'>338</a><a href='#L339' id='L339'>339</a><a href='#L340' id='L340'>340</a><a href='#L341' id='L341'>341</a><a href='#L342' id='L342'>342</a><a href='#L343' id='L343'>343</a><a href='#L344' id='L344'>344</a><a href='#L345' id='L345'>345</a><a href='#L346' id='L346'>346</a><a href='#L347' id='L347'>347</a><a href='#L348' id='L348'>348</a><a href='#L349' id='L349'>349</a><a href='#L350' id='L350'>350</a><a href='#L351' id='L351'>351</a><a href='#L352' id='L352'>352</a><a href='#L353' id='L353'>353</a><a href='#L354' id='L354'>354</a><a href='#L355' id='L355'>355</a><a href='#L356' id='L356'>356</a><a href='#L357' id='L357'>357</a><a href='#L358' id='L358'>358</a><a href='#L359' id='L359'>359</a><a href='#L360' id='L360'>360</a><a href='#L361' id='L361'>361</a><a href='#L362' id='L362'>362</a><a href='#L363' id='L363'>363</a><a href='#L364' id='L364'>364</a><a href='#L365' id='L365'>365</a><a href='#L366' id='L366'>366</a><a href='#L367' id='L367'>367</a><a href='#L368' id='L368'>368</a><a href='#L369' id='L369'>369</a><a href='#L370' id='L370'>370</a><a href='#L371' id='L371'>371</a><a href='#L372' id='L372'>372</a><a href='#L373' id='L373'>373</a><a href='#L374' id='L374'>374</a><a href='#L375' id='L375'>375</a><a href='#L376' id='L376'>376</a><a href='#L377' id='L377'>377</a><a href='#L378' id='L378'>378</a><a href='#L379' id='L379'>379</a><a href='#L380' id='L380'>380</a><a href='#L381' id='L381'>381</a><a href='#L382' id='L382'>382</a><a href='#L383' id='L383'>383</a><a href='#L384' id='L384'>384</a><a href='#L385' id='L385'>385</a><a href='#L386' id='L386'>386</a><a href='#L387' id='L387'>387</a><a href='#L388' id='L388'>388</a><a href='#L389' id='L389'>389</a><a href='#L390' id='L390'>390</a><a href='#L391' id='L391'>391</a><a href='#L392' id='L392'>392</a><a href='#L393' id='L393'>393</a><a href='#L394' id='L394'>394</a><a href='#L395' id='L395'>395</a><a href='#L396' id='L396'>396</a><a href='#L397' id='L397'>397</a><a href='#L398' id='L398'>398</a><a href='#L399' id='L399'>399</a><a href='#L400' id='L400'>400</a><a href='#L401' id='L401'>401</a><a href='#L402' id='L402'>402</a><a href='#L403' id='L403'>403</a><a href='#L404' id='L404'>404</a><a href='#L405' id='L405'>405</a><a href='#L406' id='L406'>406</a><a href='#L407' id='L407'>407</a><a href='#L408' id='L408'>408</a><a href='#L409' id='L409'>409</a><a href='#L410' id='L410'>410</a><a href='#L411' id='L411'>411</a><a href='#L412' id='L412'>412</a><a href='#L413' id='L413'>413</a><a href='#L414' id='L414'>414</a><a href='#L415' id='L415'>415</a><a href='#L416' id='L416'>416</a><a href='#L417' id='L417'>417</a><a href='#L418' id='L418'>418</a><a href='#L419' id='L419'>419</a><a href='#L420' id='L420'>420</a><a href='#L421' id='L421'>421</a><a href='#L422' id='L422'>422</a><a href='#L423' id='L423'>423</a><a href='#L424' id='L424'>424</a></div><div class="highlight markdown-code-block"><pre class=""><div class='line' id='LC1'><span class="c1"># -*- coding: utf-8 -*-</span>&#x000A;</div><div class='line' id='LC2'><span class="c1"># 央视频直播 Py 源（龙直播 play/channels + 影视 class Spider 双接口）</span>&#x000A;</div><div class='line' id='LC3'><span class="c1"># 目标站 https://www.yangshipin.cn/tv/home</span>&#x000A;</div><div class='line' id='LC4'><span class="c1">#</span>&#x000A;</div><div class='line' id='LC5'><span class="c1"># 机制（2027-01-01 实测）:</span>&#x000A;</div><div class='line' id='LC6'><span class="c1">#   频道表: 官网 capi.yangshipin.cn 导航/页面接口（protobuf）现拉为</span>&#x000A;</div><div class='line' id='LC7'><span class="c1">#     66 台: 央视21（含CCTV4K/8K/16-4K）+CGTN6+付费剧场类13+卫视26。</span>&#x000A;</div><div class='line' id='LC8'><span class="c1">#     甘肃/宁夏/青海/山西/陕西/内蒙古/西藏等卫视官网电视页没有，未进表。</span>&#x000A;</div><div class='line' id='LC9'><span class="c1">#     频道 pid/cnlid 写死下表（官网改版再更新）。</span>&#x000A;</div><div class='line' id='LC10'><span class="c1">#   取流不用网页播放器那条: player-api get_live_info 回的 _web 分片</span>&#x000A;</div><div class='line' id='LC11'><span class="c1">#     I 帧自定义加密，普通播放器灰屏（ffmpeg 实测满屏解码错、抽帧灰屏），</span>&#x000A;</div><div class='line' id='LC12'><span class="c1">#     网页靠 wasm 解密。改走央视频 App 通道 bkliveinfo.ysp.cctv.cn</span>&#x000A;</div><div class='line' id='LC13'><span class="c1">#     （cKey TEA 签名现算），回 bkoutlivecloud-cdn 的 m3u8 分片干净未加密</span>&#x000A;</div><div class='line' id='LC14'><span class="c1">#     （无 EXT-X-KEY，抽帧画面正常）。</span>&#x000A;</div><div class='line' id='LC15'><span class="c1">#   清晰度: defn=fhd 实测 CCTV1/湖南卫视/CGTN/CETV1/吉林卫视</span>&#x000A;</div><div class='line' id='LC16'><span class="c1">#     H.264 1920x1080；shd=720P，hd=540P；CCTV4K/CCTV8K 名义4K/8K，</span>&#x000A;</div><div class='line' id='LC17'><span class="c1">#     fhd/uhd/4k 档实际都是1080；付费剧场类（风云剧场等13台含卫生健康，</span>&#x000A;</div><div class='line' id='LC18'><span class="c1">#     官网标VIP）未登录也能取，shd 720P。</span>&#x000A;</div><div class='line' id='LC19'><span class="c1">#     CCTV16-4K 沙箱海外出口回地区版权不能播，手机国内直连为准。</span>&#x000A;</div><div class='line' id='LC20'><span class="c1">#   403 病根（2027-01-01 手机日志+电信代理实测）: bk 响应带</span>&#x000A;</div><div class='line' id='LC21'><span class="c1">#     http_header{UID, User-Agent:qqlive}，CDN 认 UID 头——不带时</span>&#x000A;</div><div class='line' id='LC22'><span class="c1">#     列表首拉200、分片和列表重拉全403（ali 播一片约6秒后403，</span>&#x000A;</div><div class='line' id='LC23'><span class="c1">#     dtocnc 分片直接403）；带 UID 后 ali 列表重拉/分片全200。</span>&#x000A;</div><div class='line' id='LC24'><span class="c1">#     play 必须把 http_header 原样回给播放器。vkey 有效期</span>&#x000A;</div><div class='line' id='LC25'><span class="c1">#     vkey_renew_interval=14400 秒（4小时），点台现取够用。</span>&#x000A;</div><div class='line' id='LC26'><span class="c1">#     token 绑取流出口 IP：带链行播放须走同一条链（播放器已保证），</span>&#x000A;</div><div class='line' id='LC27'><span class="c1">#     直连行手机同 IP 没问题。</span>&#x000A;</div><div class='line' id='LC28'><span class="c1">#   2027-01-01 01:45 手机再报全403: bk 按出口给不同 CDN 域名，国内</span>&#x000A;</div><div class='line' id='LC29'><span class="c1">#     出口回 hlsliveali/live-dtocnc 裸域名（无签名路径）带 UID 也403，</span>&#x000A;</div><div class='line' id='LC30'><span class="c1">#     海外出口回 outlivecloud/bkoutlivecloud 带签名路径无头也200。</span>&#x000A;</div><div class='line' id='LC31'><span class="c1">#     修法: play 现取后逐条自测（列表+首分片带 header 拉，同出口），</span>&#x000A;</div><div class='line' id='LC32'><span class="c1">#     bk/签名域名排前，选第一条真200的回播放器；全挂报错带各线状态码。</span>&#x000A;</div><div class='line' id='LC33'><span class="c1">#     体育台可能有地区版权门，国内直连为准。</span>&#x000A;</div><div class='line' id='LC34'><span class="c1">#   2027-01-01 02:05 定层: 签名路径段就是 bk 响应里的 vkey 本身。</span>&#x000A;</div><div class='line' id='LC35'><span class="c1">#     国内 bk 只回裸域名裸路径(403), 但响应带 vkey, py 自己拼</span>&#x000A;</div><div class='line' id='LC36'><span class="c1">#     https://&lt;CDN域名&gt;/&lt;vkey&gt;/&lt;cnlid&gt;.m3u8 签名线, 六个 CDN 域名</span>&#x000A;</div><div class='line' id='LC37'><span class="c1">#     (ali/dtocnc/outlivecloud 各 bk+非bk) 沙箱实测签名线200、</span>&#x000A;</div><div class='line' id='LC38'><span class="c1">#     裸路径403。play 候选=自拼签名线(原域名优先+六域名互换)</span>&#x000A;</div><div class='line' id='LC39'><span class="c1">#     自测选线, 裸线降最后兜底。网页爬不行: 网页播放器那条流</span>&#x000A;</div><div class='line' id='LC40'><span class="c1">#     I 帧自定义加密靠 wasm 解, 爬下来普通播放器灰屏, 只能走</span>&#x000A;</div><div class='line' id='LC41'><span class="c1">#     App bk 通道这条未加密线。</span>&#x000A;</div><div class='line' id='LC42'><span class="c1">#   2027-01-01 01:52 手机自测全400: 不是自测写坏。播放器给</span>&#x000A;</div><div class='line' id='LC43'><span class="c1">#     requests 打了 Java 兜底补丁（403/429 等触发 OkHttp 重拉,</span>&#x000A;</div><div class='line' id='LC44'><span class="c1">#     取状态码小者）: CDN 真回403, Java 兜底回400, 400&lt;403</span>&#x000A;</div><div class='line' id='LC45'><span class="c1">#     被取小盖成400。两 py 自测改 urllib 直拉拿真状态码;</span>&#x000A;</div><div class='line' id='LC46'><span class="c1">#     央视频 fhd 全挂再试 shd/hd。官网 tv/home 沙箱200未改版,</span>&#x000A;</div><div class='line' id='LC47'><span class="c1">#     网页播不了多半出口被限/网页流加密, 非整站下线。</span>&#x000A;</div><div class='line' id='LC48'><span class="c1"># 用法（龙直播名单行，py 放 live/py/，大陆直连不用链）:</span>&#x000A;</div><div class='line' id='LC49'><span class="c1">#   CCTV1,py://yangshipin.py?id=cctv1|EXO硬解</span>&#x000A;</div><div class='line' id='LC50'><span class="c1">#   参数 defn 可选: fhd(默认1080) / shd(720) / hd(540)，付费台默认 shd</span>&#x000A;</div><div class='line' id='LC51'><span class="c1">#   2027-01-01 02:21 手机: 多数出画但慢(1-4秒), 云南/贵州/河北</span>&#x000A;</div><div class='line' id='LC52'><span class="c1">#     自测过后 EXO 403。曾改候选4并发并行强自测(列表+重拉+</span>&#x000A;</div><div class='line' id='LC53'><span class="c1">#     首末分片), 02:25 手机日志全台签名线全403: 并行强自测</span>&#x000A;</div><div class='line' id='LC54'><span class="c1">#     把出口锤封了(每点一台=8候选×4请求×3档, CDN 按出口限流)。</span>&#x000A;</div><div class='line' id='LC55'><span class="c1">#   2027-01-01 02:27 改回克制版: 去掉全部自测和 shd/hd 降档重试,</span>&#x000A;</div><div class='line' id='LC56'><span class="c1">#     每点一台只打一次 bk, 只拼一条签名线直接回播放器——域名用</span>&#x000A;</div><div class='line' id='LC57'><span class="c1">#     上次胜出的 best_host(缓存文件里有才用), 没有用</span>&#x000A;</div><div class='line' id='LC58'><span class="c1">#     outlivecloud-cdn.ysp.cctv.cn(02:21 CCTV1/江苏卫视该域名</span>&#x000A;</div><div class='line' id='LC59'><span class="c1">#     出画)。出口已被封时换上也不会立刻好: 等封解(别反复切台</span>&#x000A;</div><div class='line' id='LC60'><span class="c1">#     试, 越试封越久), 或换网络出口再点; 解封后单线直回,</span>&#x000A;</div><div class='line' id='LC61'><span class="c1">#     不再有自测请求锤 CDN。</span>&#x000A;</div><div class='line' id='LC62'><span class="kn">import</span> <span class="nn">os</span><span class="p">,</span> <span class="n">sys</span><span class="p">,</span> <span class="n">time</span><span class="p">,</span> <span class="n">json</span><span class="p">,</span> <span class="n">re</span><span class="p">,</span> <span class="n">struct</span><span class="p">,</span> <span class="n">base64</span><span class="p">,</span> <span class="n">uuid</span>&#x000A;</div><div class='line' id='LC63'><span class="kn">from</span> <span class="nn">urllib.parse</span> <span class="kn">import</span> <span class="n">parse_qs</span><span class="p">,</span> <span class="n">urlencode</span>&#x000A;</div><div class='line' id='LC64'><span class="n">sys</span><span class="p">.</span><span class="n">path</span><span class="p">.</span><span class="n">append</span><span class="p">(</span><span class="s">'..'</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC65'><span class="k">try</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC66'>    <span class="kn">from</span> <span class="nn">base.spider</span> <span class="kn">import</span> <span class="n">Spider</span> <span class="k">as</span> <span class="n">BaseSpider</span>&#x000A;</div><div class='line' id='LC67'><span class="k">except</span> <span class="nb">Exception</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC68'>    <span class="k">class</span> <span class="nc">BaseSpider</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC69'>        <span class="k">def</span> <span class="nf">__init__</span><span class="p">(</span><span class="bp">self</span><span class="p">):</span> <span class="k">pass</span>&#x000A;</div><div class='line' id='LC70'>&#x000A;</div><div class='line' id='LC71'><span class="c1"># (slug, 台名, cnlid, pid, defn, 分组)</span>&#x000A;</div><div class='line' id='LC72'><span class="n">CHANNELS</span> <span class="o">=</span> <span class="p">[</span>&#x000A;</div><div class='line' id='LC73'>    <span class="p">(</span><span class="s">'cctv1'</span><span class="p">,</span> <span class="s">'CCTV1'</span><span class="p">,</span> <span class="s">'2024078201'</span><span class="p">,</span> <span class="s">'600001859'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC74'>    <span class="p">(</span><span class="s">'cctv2'</span><span class="p">,</span> <span class="s">'CCTV2'</span><span class="p">,</span> <span class="s">'2024075401'</span><span class="p">,</span> <span class="s">'600001800'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC75'>    <span class="p">(</span><span class="s">'cctv3'</span><span class="p">,</span> <span class="s">'CCTV3'</span><span class="p">,</span> <span class="s">'2024068501'</span><span class="p">,</span> <span class="s">'600001801'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC76'>    <span class="p">(</span><span class="s">'cctv4'</span><span class="p">,</span> <span class="s">'CCTV4'</span><span class="p">,</span> <span class="s">'2029797101'</span><span class="p">,</span> <span class="s">'600001814'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC77'>    <span class="p">(</span><span class="s">'cctv5'</span><span class="p">,</span> <span class="s">'CCTV5'</span><span class="p">,</span> <span class="s">'2024078401'</span><span class="p">,</span> <span class="s">'600001818'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC78'>    <span class="p">(</span><span class="s">'cctv5plus'</span><span class="p">,</span> <span class="s">'CCTV5+'</span><span class="p">,</span> <span class="s">'2024078001'</span><span class="p">,</span> <span class="s">'600001817'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC79'>    <span class="p">(</span><span class="s">'cctv6'</span><span class="p">,</span> <span class="s">'CCTV6'</span><span class="p">,</span> <span class="s">'2030868901'</span><span class="p">,</span> <span class="s">'600001802'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC80'>    <span class="p">(</span><span class="s">'cctv7'</span><span class="p">,</span> <span class="s">'CCTV7'</span><span class="p">,</span> <span class="s">'2024072001'</span><span class="p">,</span> <span class="s">'600004092'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC81'>    <span class="p">(</span><span class="s">'cctv8'</span><span class="p">,</span> <span class="s">'CCTV8'</span><span class="p">,</span> <span class="s">'2029793001'</span><span class="p">,</span> <span class="s">'600001803'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC82'>    <span class="p">(</span><span class="s">'cctv9'</span><span class="p">,</span> <span class="s">'CCTV9'</span><span class="p">,</span> <span class="s">'2024078601'</span><span class="p">,</span> <span class="s">'600004078'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC83'>    <span class="p">(</span><span class="s">'cctv10'</span><span class="p">,</span> <span class="s">'CCTV10'</span><span class="p">,</span> <span class="s">'2024078701'</span><span class="p">,</span> <span class="s">'600001805'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC84'>    <span class="p">(</span><span class="s">'cctv11'</span><span class="p">,</span> <span class="s">'CCTV11'</span><span class="p">,</span> <span class="s">'2027248701'</span><span class="p">,</span> <span class="s">'600001806'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC85'>    <span class="p">(</span><span class="s">'cctv12'</span><span class="p">,</span> <span class="s">'CCTV12'</span><span class="p">,</span> <span class="s">'2027248801'</span><span class="p">,</span> <span class="s">'600001807'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC86'>    <span class="p">(</span><span class="s">'cctv13'</span><span class="p">,</span> <span class="s">'CCTV13'</span><span class="p">,</span> <span class="s">'2029797201'</span><span class="p">,</span> <span class="s">'600001811'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC87'>    <span class="p">(</span><span class="s">'cctv14'</span><span class="p">,</span> <span class="s">'CCTV14'</span><span class="p">,</span> <span class="s">'2027248901'</span><span class="p">,</span> <span class="s">'600001809'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC88'>    <span class="p">(</span><span class="s">'cctv15'</span><span class="p">,</span> <span class="s">'CCTV15'</span><span class="p">,</span> <span class="s">'2027249001'</span><span class="p">,</span> <span class="s">'600001815'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC89'>    <span class="p">(</span><span class="s">'cctv16'</span><span class="p">,</span> <span class="s">'CCTV16'</span><span class="p">,</span> <span class="s">'2027249101'</span><span class="p">,</span> <span class="s">'600098637'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC90'>    <span class="p">(</span><span class="s">'cctv164k'</span><span class="p">,</span> <span class="s">'CCTV164K'</span><span class="p">,</span> <span class="s">'2027249301'</span><span class="p">,</span> <span class="s">'600099502'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC91'>    <span class="p">(</span><span class="s">'cctv17'</span><span class="p">,</span> <span class="s">'CCTV17'</span><span class="p">,</span> <span class="s">'2027249401'</span><span class="p">,</span> <span class="s">'600001810'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC92'>    <span class="p">(</span><span class="s">'cctv4k'</span><span class="p">,</span> <span class="s">'CCTV4K'</span><span class="p">,</span> <span class="s">'2029810301'</span><span class="p">,</span> <span class="s">'600002264'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC93'>    <span class="p">(</span><span class="s">'cctv8k'</span><span class="p">,</span> <span class="s">'CCTV8K'</span><span class="p">,</span> <span class="s">'2026774101'</span><span class="p">,</span> <span class="s">'600156816'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC94'>    <span class="p">(</span><span class="s">'cgtn'</span><span class="p">,</span> <span class="s">'CGTN'</span><span class="p">,</span> <span class="s">'2024181701'</span><span class="p">,</span> <span class="s">'600014550'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC95'>    <span class="p">(</span><span class="s">'cgtnfr'</span><span class="p">,</span> <span class="s">'CGTN法语'</span><span class="p">,</span> <span class="s">'2024181801'</span><span class="p">,</span> <span class="s">'600084704'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC96'>    <span class="p">(</span><span class="s">'cgtnru'</span><span class="p">,</span> <span class="s">'CGTN俄语'</span><span class="p">,</span> <span class="s">'2024181901'</span><span class="p">,</span> <span class="s">'600084758'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC97'>    <span class="p">(</span><span class="s">'cgtnar'</span><span class="p">,</span> <span class="s">'CGTN阿拉伯语'</span><span class="p">,</span> <span class="s">'2024182001'</span><span class="p">,</span> <span class="s">'600084782'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC98'>    <span class="p">(</span><span class="s">'cgtnes'</span><span class="p">,</span> <span class="s">'CGTN西班牙语'</span><span class="p">,</span> <span class="s">'2024182101'</span><span class="p">,</span> <span class="s">'600084744'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC99'>    <span class="p">(</span><span class="s">'cgtndoc'</span><span class="p">,</span> <span class="s">'CGTN纪录'</span><span class="p">,</span> <span class="s">'2024182301'</span><span class="p">,</span> <span class="s">'600084781'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'央视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC100'>    <span class="p">(</span><span class="s">'bjws'</span><span class="p">,</span> <span class="s">'北京卫视'</span><span class="p">,</span> <span class="s">'2024052703'</span><span class="p">,</span> <span class="s">'600002309'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC101'>    <span class="p">(</span><span class="s">'jsws'</span><span class="p">,</span> <span class="s">'江苏卫视'</span><span class="p">,</span> <span class="s">'2024171103'</span><span class="p">,</span> <span class="s">'600002521'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC102'>    <span class="p">(</span><span class="s">'dfws'</span><span class="p">,</span> <span class="s">'东方卫视'</span><span class="p">,</span> <span class="s">'2024054503'</span><span class="p">,</span> <span class="s">'600002483'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC103'>    <span class="p">(</span><span class="s">'zjws'</span><span class="p">,</span> <span class="s">'浙江卫视'</span><span class="p">,</span> <span class="s">'2024054703'</span><span class="p">,</span> <span class="s">'600002520'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC104'>    <span class="p">(</span><span class="s">'hnws'</span><span class="p">,</span> <span class="s">'湖南卫视'</span><span class="p">,</span> <span class="s">'2024054803'</span><span class="p">,</span> <span class="s">'600002475'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC105'>    <span class="p">(</span><span class="s">'hbws'</span><span class="p">,</span> <span class="s">'湖北卫视'</span><span class="p">,</span> <span class="s">'2024171203'</span><span class="p">,</span> <span class="s">'600002508'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC106'>    <span class="p">(</span><span class="s">'gdws'</span><span class="p">,</span> <span class="s">'广东卫视'</span><span class="p">,</span> <span class="s">'2024060903'</span><span class="p">,</span> <span class="s">'600002485'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC107'>    <span class="p">(</span><span class="s">'gxws'</span><span class="p">,</span> <span class="s">'广西卫视'</span><span class="p">,</span> <span class="s">'2024060703'</span><span class="p">,</span> <span class="s">'600002509'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC108'>    <span class="p">(</span><span class="s">'jlws'</span><span class="p">,</span> <span class="s">'吉林卫视'</span><span class="p">,</span> <span class="s">'2051219401'</span><span class="p">,</span> <span class="s">'610007058'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC109'>    <span class="p">(</span><span class="s">'hljws'</span><span class="p">,</span> <span class="s">'黑龙江卫视'</span><span class="p">,</span> <span class="s">'2029797003'</span><span class="p">,</span> <span class="s">'600002498'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC110'>    <span class="p">(</span><span class="s">'hainanws'</span><span class="p">,</span> <span class="s">'海南卫视'</span><span class="p">,</span> <span class="s">'2024055603'</span><span class="p">,</span> <span class="s">'600002506'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC111'>    <span class="p">(</span><span class="s">'cqws'</span><span class="p">,</span> <span class="s">'重庆卫视'</span><span class="p">,</span> <span class="s">'2024061103'</span><span class="p">,</span> <span class="s">'600002531'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC112'>    <span class="p">(</span><span class="s">'szws'</span><span class="p">,</span> <span class="s">'深圳卫视'</span><span class="p">,</span> <span class="s">'2024061303'</span><span class="p">,</span> <span class="s">'600002481'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC113'>    <span class="p">(</span><span class="s">'scws'</span><span class="p">,</span> <span class="s">'四川卫视'</span><span class="p">,</span> <span class="s">'2024061403'</span><span class="p">,</span> <span class="s">'600002516'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC114'>    <span class="p">(</span><span class="s">'henanws'</span><span class="p">,</span> <span class="s">'河南卫视'</span><span class="p">,</span> <span class="s">'2029797303'</span><span class="p">,</span> <span class="s">'600002525'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC115'>    <span class="p">(</span><span class="s">'dnws'</span><span class="p">,</span> <span class="s">'东南卫视'</span><span class="p">,</span> <span class="s">'2024061503'</span><span class="p">,</span> <span class="s">'600002484'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC116'>    <span class="p">(</span><span class="s">'ynws'</span><span class="p">,</span> <span class="s">'云南卫视'</span><span class="p">,</span> <span class="s">'2051121303'</span><span class="p">,</span> <span class="s">'600190402'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC117'>    <span class="p">(</span><span class="s">'gzws'</span><span class="p">,</span> <span class="s">'贵州卫视'</span><span class="p">,</span> <span class="s">'2024061603'</span><span class="p">,</span> <span class="s">'600002490'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC118'>    <span class="p">(</span><span class="s">'jxws'</span><span class="p">,</span> <span class="s">'江西卫视'</span><span class="p">,</span> <span class="s">'2024061703'</span><span class="p">,</span> <span class="s">'600002503'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC119'>    <span class="p">(</span><span class="s">'lnws'</span><span class="p">,</span> <span class="s">'辽宁卫视'</span><span class="p">,</span> <span class="s">'2024171303'</span><span class="p">,</span> <span class="s">'600002505'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC120'>    <span class="p">(</span><span class="s">'ahws'</span><span class="p">,</span> <span class="s">'安徽卫视'</span><span class="p">,</span> <span class="s">'2024171403'</span><span class="p">,</span> <span class="s">'600002532'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC121'>    <span class="p">(</span><span class="s">'hebws'</span><span class="p">,</span> <span class="s">'河北卫视'</span><span class="p">,</span> <span class="s">'2024171503'</span><span class="p">,</span> <span class="s">'600002493'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC122'>    <span class="p">(</span><span class="s">'sdws'</span><span class="p">,</span> <span class="s">'山东卫视'</span><span class="p">,</span> <span class="s">'2029787903'</span><span class="p">,</span> <span class="s">'600002513'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC123'>    <span class="p">(</span><span class="s">'tjws'</span><span class="p">,</span> <span class="s">'天津卫视'</span><span class="p">,</span> <span class="s">'2019927003'</span><span class="p">,</span> <span class="s">'600152137'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC124'>    <span class="p">(</span><span class="s">'xjws'</span><span class="p">,</span> <span class="s">'新疆卫视'</span><span class="p">,</span> <span class="s">'2050898603'</span><span class="p">,</span> <span class="s">'600152138'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC125'>    <span class="p">(</span><span class="s">'fyjc'</span><span class="p">,</span> <span class="s">'风云剧场'</span><span class="p">,</span> <span class="s">'2025637103'</span><span class="p">,</span> <span class="s">'600099658'</span><span class="p">,</span> <span class="s">'shd'</span><span class="p">,</span> <span class="s">'其他'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC126'>    <span class="p">(</span><span class="s">'dyjc'</span><span class="p">,</span> <span class="s">'第一剧场'</span><span class="p">,</span> <span class="s">'2026874203'</span><span class="p">,</span> <span class="s">'600099655'</span><span class="p">,</span> <span class="s">'shd'</span><span class="p">,</span> <span class="s">'其他'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC127'>    <span class="p">(</span><span class="s">'hjjc'</span><span class="p">,</span> <span class="s">'怀旧剧场'</span><span class="p">,</span> <span class="s">'2026874303'</span><span class="p">,</span> <span class="s">'600099620'</span><span class="p">,</span> <span class="s">'shd'</span><span class="p">,</span> <span class="s">'其他'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC128'>    <span class="p">(</span><span class="s">'sjdl'</span><span class="p">,</span> <span class="s">'世界地理'</span><span class="p">,</span> <span class="s">'2026874403'</span><span class="p">,</span> <span class="s">'600099637'</span><span class="p">,</span> <span class="s">'shd'</span><span class="p">,</span> <span class="s">'其他'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC129'>    <span class="p">(</span><span class="s">'fyyy'</span><span class="p">,</span> <span class="s">'风云音乐'</span><span class="p">,</span> <span class="s">'2026874503'</span><span class="p">,</span> <span class="s">'600099660'</span><span class="p">,</span> <span class="s">'shd'</span><span class="p">,</span> <span class="s">'其他'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC130'>    <span class="p">(</span><span class="s">'bqkj'</span><span class="p">,</span> <span class="s">'兵器科技'</span><span class="p">,</span> <span class="s">'2026874603'</span><span class="p">,</span> <span class="s">'600099649'</span><span class="p">,</span> <span class="s">'shd'</span><span class="p">,</span> <span class="s">'其他'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC131'>    <span class="p">(</span><span class="s">'fyzq'</span><span class="p">,</span> <span class="s">'风云足球'</span><span class="p">,</span> <span class="s">'2026966203'</span><span class="p">,</span> <span class="s">'600099636'</span><span class="p">,</span> <span class="s">'shd'</span><span class="p">,</span> <span class="s">'其他'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC132'>    <span class="p">(</span><span class="s">'golf'</span><span class="p">,</span> <span class="s">'高尔夫网球'</span><span class="p">,</span> <span class="s">'2026874703'</span><span class="p">,</span> <span class="s">'600099659'</span><span class="p">,</span> <span class="s">'shd'</span><span class="p">,</span> <span class="s">'其他'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC133'>    <span class="p">(</span><span class="s">'nxss'</span><span class="p">,</span> <span class="s">'女性时尚'</span><span class="p">,</span> <span class="s">'2026874803'</span><span class="p">,</span> <span class="s">'600099650'</span><span class="p">,</span> <span class="s">'shd'</span><span class="p">,</span> <span class="s">'其他'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC134'>    <span class="p">(</span><span class="s">'whjp'</span><span class="p">,</span> <span class="s">'央视文化精品'</span><span class="p">,</span> <span class="s">'2026874903'</span><span class="p">,</span> <span class="s">'600099653'</span><span class="p">,</span> <span class="s">'shd'</span><span class="p">,</span> <span class="s">'其他'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC135'>    <span class="p">(</span><span class="s">'tq'</span><span class="p">,</span> <span class="s">'央视台球'</span><span class="p">,</span> <span class="s">'2026875003'</span><span class="p">,</span> <span class="s">'600099652'</span><span class="p">,</span> <span class="s">'shd'</span><span class="p">,</span> <span class="s">'其他'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC136'>    <span class="p">(</span><span class="s">'dszn'</span><span class="p">,</span> <span class="s">'电视指南'</span><span class="p">,</span> <span class="s">'2026875103'</span><span class="p">,</span> <span class="s">'600099656'</span><span class="p">,</span> <span class="s">'shd'</span><span class="p">,</span> <span class="s">'其他'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC137'>    <span class="p">(</span><span class="s">'wsjk'</span><span class="p">,</span> <span class="s">'卫生健康'</span><span class="p">,</span> <span class="s">'2025637003'</span><span class="p">,</span> <span class="s">'600099651'</span><span class="p">,</span> <span class="s">'shd'</span><span class="p">,</span> <span class="s">'其他'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC138'>    <span class="p">(</span><span class="s">'cetv1'</span><span class="p">,</span> <span class="s">'CETV1'</span><span class="p">,</span> <span class="s">'2022823801'</span><span class="p">,</span> <span class="s">'600171827'</span><span class="p">,</span> <span class="s">'fhd'</span><span class="p">,</span> <span class="s">'其他'</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC139'><span class="p">]</span>&#x000A;</div><div class='line' id='LC140'><span class="n">CHAN</span> <span class="o">=</span> <span class="p">{</span><span class="n">c</span><span class="p">[</span><span class="mi">0</span><span class="p">]:</span> <span class="n">c</span> <span class="k">for</span> <span class="n">c</span> <span class="ow">in</span> <span class="n">CHANNELS</span><span class="p">}</span>&#x000A;</div><div class='line' id='LC141'>&#x000A;</div><div class='line' id='LC142'><span class="n">_CK_PLATFORM</span> <span class="o">=</span> <span class="mi">4330403</span>&#x000A;</div><div class='line' id='LC143'><span class="n">_CK_APPVER</span> <span class="o">=</span> <span class="s">'V8.22.1035.3031'</span>&#x000A;</div><div class='line' id='LC144'><span class="n">_CK_TEA</span> <span class="o">=</span> <span class="nb">bytes</span><span class="p">.</span><span class="n">fromhex</span><span class="p">(</span><span class="s">'59b2f7cf725ef43c34fdd7c123411ed3'</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC145'><span class="n">_CK_GTEA</span> <span class="o">=</span> <span class="nb">bytes</span><span class="p">.</span><span class="n">fromhex</span><span class="p">(</span><span class="s">'110DBEC10C23E7D2E56A1CAD6914EF1B'</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC146'><span class="n">_CK_XOR</span> <span class="o">=</span> <span class="nb">bytes</span><span class="p">([</span><span class="mh">0x84</span><span class="p">,</span> <span class="mh">0x2e</span><span class="p">,</span> <span class="mh">0xed</span><span class="p">,</span> <span class="mh">0x08</span><span class="p">,</span> <span class="mh">0xf0</span><span class="p">,</span> <span class="mh">0x66</span><span class="p">,</span> <span class="mh">0xe6</span><span class="p">,</span> <span class="mh">0xea</span><span class="p">,</span> <span class="mh">0x48</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC147'>                 <span class="mh">0xb4</span><span class="p">,</span> <span class="mh">0xca</span><span class="p">,</span> <span class="mh">0xa9</span><span class="p">,</span> <span class="mh">0x91</span><span class="p">,</span> <span class="mh">0xed</span><span class="p">,</span> <span class="mh">0x6f</span><span class="p">,</span> <span class="mh">0xf3</span><span class="p">])</span>&#x000A;</div><div class='line' id='LC148'><span class="n">_CK_GXOR</span> <span class="o">=</span> <span class="nb">bytes</span><span class="p">([</span><span class="mh">0xb3</span><span class="p">,</span> <span class="mh">0xc9</span><span class="p">,</span> <span class="mh">0x53</span><span class="p">,</span> <span class="mh">0xa0</span><span class="p">,</span> <span class="mh">0x69</span><span class="p">,</span> <span class="mh">0x13</span><span class="p">,</span> <span class="mh">0xad</span><span class="p">,</span> <span class="mh">0x4d</span><span class="p">])</span>&#x000A;</div><div class='line' id='LC149'>&#x000A;</div><div class='line' id='LC150'>&#x000A;</div><div class='line' id='LC151'><span class="k">def</span> <span class="nf">_u32</span><span class="p">(</span><span class="n">v</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC152'>    <span class="k">return</span> <span class="n">v</span> <span class="o">&amp;</span> <span class="mh">0xFFFFFFFF</span>&#x000A;</div><div class='line' id='LC153'>&#x000A;</div><div class='line' id='LC154'>&#x000A;</div><div class='line' id='LC155'><span class="k">def</span> <span class="nf">_tea_blk</span><span class="p">(</span><span class="n">blk</span><span class="p">,</span> <span class="n">key</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC156'>    <span class="n">y</span><span class="p">,</span> <span class="n">z</span> <span class="o">=</span> <span class="n">struct</span><span class="p">.</span><span class="n">unpack</span><span class="p">(</span><span class="s">'&gt;2I'</span><span class="p">,</span> <span class="n">blk</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC157'>    <span class="n">k</span> <span class="o">=</span> <span class="n">struct</span><span class="p">.</span><span class="n">unpack</span><span class="p">(</span><span class="s">'&gt;4I'</span><span class="p">,</span> <span class="n">key</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC158'>    <span class="n">s</span> <span class="o">=</span> <span class="mi">0</span>&#x000A;</div><div class='line' id='LC159'>    <span class="k">for</span> <span class="n">_</span> <span class="ow">in</span> <span class="nb">range</span><span class="p">(</span><span class="mi">16</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC160'>        <span class="n">s</span> <span class="o">=</span> <span class="n">_u32</span><span class="p">(</span><span class="n">s</span> <span class="o">+</span> <span class="mh">0x9e3779b9</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC161'>        <span class="n">y</span> <span class="o">=</span> <span class="n">_u32</span><span class="p">(</span><span class="n">y</span> <span class="o">+</span> <span class="n">_u32</span><span class="p">(</span><span class="n">_u32</span><span class="p">(</span><span class="n">_u32</span><span class="p">(</span><span class="n">z</span> <span class="o">&lt;&lt;</span> <span class="mi">4</span><span class="p">)</span> <span class="o">+</span> <span class="n">k</span><span class="p">[</span><span class="mi">0</span><span class="p">])</span> <span class="o">^</span> <span class="n">_u32</span><span class="p">(</span><span class="n">z</span> <span class="o">+</span> <span class="n">s</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC162'>                          <span class="o">^</span> <span class="n">_u32</span><span class="p">((</span><span class="n">z</span> <span class="o">&gt;&gt;</span> <span class="mi">5</span><span class="p">)</span> <span class="o">+</span> <span class="n">k</span><span class="p">[</span><span class="mi">1</span><span class="p">])))</span>&#x000A;</div><div class='line' id='LC163'>        <span class="n">z</span> <span class="o">=</span> <span class="n">_u32</span><span class="p">(</span><span class="n">z</span> <span class="o">+</span> <span class="n">_u32</span><span class="p">(</span><span class="n">_u32</span><span class="p">(</span><span class="n">_u32</span><span class="p">(</span><span class="n">y</span> <span class="o">&lt;&lt;</span> <span class="mi">4</span><span class="p">)</span> <span class="o">+</span> <span class="n">k</span><span class="p">[</span><span class="mi">2</span><span class="p">])</span> <span class="o">^</span> <span class="n">_u32</span><span class="p">(</span><span class="n">y</span> <span class="o">+</span> <span class="n">s</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC164'>                          <span class="o">^</span> <span class="n">_u32</span><span class="p">((</span><span class="n">y</span> <span class="o">&gt;&gt;</span> <span class="mi">5</span><span class="p">)</span> <span class="o">+</span> <span class="n">k</span><span class="p">[</span><span class="mi">3</span><span class="p">])))</span>&#x000A;</div><div class='line' id='LC165'>    <span class="k">return</span> <span class="n">struct</span><span class="p">.</span><span class="n">pack</span><span class="p">(</span><span class="s">'&gt;2I'</span><span class="p">,</span> <span class="n">y</span><span class="p">,</span> <span class="n">z</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC166'>&#x000A;</div><div class='line' id='LC167'>&#x000A;</div><div class='line' id='LC168'><span class="k">def</span> <span class="nf">_cksum</span><span class="p">(</span><span class="n">buf</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC169'>    <span class="n">v</span> <span class="o">=</span> <span class="mi">0</span>&#x000A;</div><div class='line' id='LC170'>    <span class="k">for</span> <span class="n">b</span> <span class="ow">in</span> <span class="n">buf</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC171'>        <span class="n">v</span> <span class="o">=</span> <span class="p">(</span><span class="mh">0x83</span> <span class="o">*</span> <span class="n">v</span> <span class="o">+</span> <span class="n">b</span><span class="p">)</span> <span class="o">&amp;</span> <span class="mh">0x7fffffff</span>&#x000A;</div><div class='line' id='LC172'>    <span class="k">return</span> <span class="n">v</span>&#x000A;</div><div class='line' id='LC173'>&#x000A;</div><div class='line' id='LC174'>&#x000A;</div><div class='line' id='LC175'><span class="k">def</span> <span class="nf">_tea_pkt</span><span class="p">(</span><span class="n">data</span><span class="p">,</span> <span class="n">key</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC176'>    <span class="n">pad</span> <span class="o">=</span> <span class="p">(</span><span class="mi">8</span> <span class="o">-</span> <span class="p">((</span><span class="nb">len</span><span class="p">(</span><span class="n">data</span><span class="p">)</span> <span class="o">+</span> <span class="mi">10</span><span class="p">)</span> <span class="o">%</span> <span class="mi">8</span><span class="p">))</span> <span class="o">%</span> <span class="mi">8</span>&#x000A;</div><div class='line' id='LC177'>    <span class="n">plain</span> <span class="o">=</span> <span class="p">(</span><span class="nb">bytes</span><span class="p">([(</span><span class="n">os</span><span class="p">.</span><span class="n">urandom</span><span class="p">(</span><span class="mi">1</span><span class="p">)[</span><span class="mi">0</span><span class="p">]</span> <span class="o">&amp;</span> <span class="mh">0xf8</span><span class="p">)</span> <span class="o">|</span> <span class="n">pad</span><span class="p">])</span> <span class="o">+</span> <span class="n">os</span><span class="p">.</span><span class="n">urandom</span><span class="p">(</span><span class="n">pad</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC178'>             <span class="o">+</span> <span class="n">os</span><span class="p">.</span><span class="n">urandom</span><span class="p">(</span><span class="mi">2</span><span class="p">)</span> <span class="o">+</span> <span class="n">data</span> <span class="o">+</span> <span class="nb">bytes</span><span class="p">(</span><span class="mi">7</span><span class="p">))</span>&#x000A;</div><div class='line' id='LC179'>    <span class="n">out</span><span class="p">,</span> <span class="n">pp</span><span class="p">,</span> <span class="n">pc</span> <span class="o">=</span> <span class="sa">b</span><span class="s">''</span><span class="p">,</span> <span class="nb">bytes</span><span class="p">(</span><span class="mi">8</span><span class="p">),</span> <span class="nb">bytes</span><span class="p">(</span><span class="mi">8</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC180'>    <span class="k">for</span> <span class="n">off</span> <span class="ow">in</span> <span class="nb">range</span><span class="p">(</span><span class="mi">0</span><span class="p">,</span> <span class="nb">len</span><span class="p">(</span><span class="n">plain</span><span class="p">),</span> <span class="mi">8</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC181'>        <span class="n">mixed</span> <span class="o">=</span> <span class="nb">bytes</span><span class="p">(</span><span class="n">a</span> <span class="o">^</span> <span class="n">b</span> <span class="k">for</span> <span class="n">a</span><span class="p">,</span> <span class="n">b</span> <span class="ow">in</span> <span class="nb">zip</span><span class="p">(</span><span class="n">plain</span><span class="p">[</span><span class="n">off</span><span class="p">:</span><span class="n">off</span> <span class="o">+</span> <span class="mi">8</span><span class="p">],</span> <span class="n">pc</span><span class="p">))</span>&#x000A;</div><div class='line' id='LC182'>        <span class="n">enc</span> <span class="o">=</span> <span class="n">_tea_blk</span><span class="p">(</span><span class="n">mixed</span><span class="p">,</span> <span class="n">key</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC183'>        <span class="n">cipher</span> <span class="o">=</span> <span class="nb">bytes</span><span class="p">(</span><span class="n">a</span> <span class="o">^</span> <span class="n">b</span> <span class="k">for</span> <span class="n">a</span><span class="p">,</span> <span class="n">b</span> <span class="ow">in</span> <span class="nb">zip</span><span class="p">(</span><span class="n">enc</span><span class="p">,</span> <span class="n">pp</span><span class="p">))</span>&#x000A;</div><div class='line' id='LC184'>        <span class="n">out</span> <span class="o">+=</span> <span class="n">cipher</span>&#x000A;</div><div class='line' id='LC185'>        <span class="n">pp</span><span class="p">,</span> <span class="n">pc</span> <span class="o">=</span> <span class="n">mixed</span><span class="p">,</span> <span class="n">cipher</span>&#x000A;</div><div class='line' id='LC186'>    <span class="k">return</span> <span class="n">out</span>&#x000A;</div><div class='line' id='LC187'>&#x000A;</div><div class='line' id='LC188'>&#x000A;</div><div class='line' id='LC189'><span class="k">def</span> <span class="nf">_lp</span><span class="p">(</span><span class="n">s</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC190'>    <span class="n">d</span> <span class="o">=</span> <span class="n">s</span><span class="p">.</span><span class="n">encode</span><span class="p">()</span> <span class="k">if</span> <span class="nb">isinstance</span><span class="p">(</span><span class="n">s</span><span class="p">,</span> <span class="nb">str</span><span class="p">)</span> <span class="k">else</span> <span class="n">s</span>&#x000A;</div><div class='line' id='LC191'>    <span class="k">return</span> <span class="n">struct</span><span class="p">.</span><span class="n">pack</span><span class="p">(</span><span class="s">'&gt;H'</span><span class="p">,</span> <span class="nb">len</span><span class="p">(</span><span class="n">d</span><span class="p">))</span> <span class="o">+</span> <span class="n">d</span>&#x000A;</div><div class='line' id='LC192'>&#x000A;</div><div class='line' id='LC193'>&#x000A;</div><div class='line' id='LC194'><span class="k">def</span> <span class="nf">_ck_guard</span><span class="p">(</span><span class="n">ts</span><span class="p">,</span> <span class="n">guid</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC195'>    <span class="k">def</span> <span class="nf">tail</span><span class="p">(</span><span class="n">v</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC196'>        <span class="n">t</span> <span class="o">=</span> <span class="nb">str</span><span class="p">(</span><span class="n">v</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC197'>        <span class="k">return</span> <span class="n">t</span><span class="p">[</span><span class="o">-</span><span class="mi">5</span><span class="p">:]</span> <span class="k">if</span> <span class="nb">len</span><span class="p">(</span><span class="n">t</span><span class="p">)</span> <span class="o">&gt;=</span> <span class="mi">5</span> <span class="k">else</span> <span class="s">''</span>&#x000A;</div><div class='line' id='LC198'>    <span class="n">body</span> <span class="o">=</span> <span class="p">(</span><span class="n">struct</span><span class="p">.</span><span class="n">pack</span><span class="p">(</span><span class="s">'&gt;I'</span><span class="p">,</span> <span class="n">ts</span><span class="p">)</span> <span class="o">+</span> <span class="n">_lp</span><span class="p">(</span><span class="n">tail</span><span class="p">(</span><span class="n">guid</span><span class="p">))</span> <span class="o">+</span> <span class="n">_lp</span><span class="p">(</span><span class="n">tail</span><span class="p">(</span><span class="s">'null'</span><span class="p">))</span>&#x000A;</div><div class='line' id='LC199'>            <span class="o">+</span> <span class="n">_lp</span><span class="p">(</span><span class="n">tail</span><span class="p">(</span><span class="s">'null'</span><span class="p">))</span> <span class="o">+</span> <span class="n">_lp</span><span class="p">(</span><span class="s">'-1'</span><span class="p">))</span>&#x000A;</div><div class='line' id='LC200'>    <span class="n">plain</span> <span class="o">=</span> <span class="n">_lp</span><span class="p">(</span><span class="n">body</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC201'>    <span class="n">enc</span> <span class="o">=</span> <span class="n">_tea_pkt</span><span class="p">(</span><span class="n">plain</span><span class="p">,</span> <span class="n">_CK_GTEA</span><span class="p">)</span> <span class="o">+</span> <span class="n">struct</span><span class="p">.</span><span class="n">pack</span><span class="p">(</span><span class="s">'&gt;I'</span><span class="p">,</span> <span class="n">_cksum</span><span class="p">(</span><span class="n">plain</span><span class="p">))</span>&#x000A;</div><div class='line' id='LC202'>    <span class="n">enc</span> <span class="o">=</span> <span class="nb">bytes</span><span class="p">(</span><span class="n">a</span> <span class="o">^</span> <span class="n">_CK_GXOR</span><span class="p">[</span><span class="n">i</span> <span class="o">&amp;</span> <span class="mi">7</span><span class="p">]</span> <span class="k">for</span> <span class="n">i</span><span class="p">,</span> <span class="n">a</span> <span class="ow">in</span> <span class="nb">enumerate</span><span class="p">(</span><span class="n">enc</span><span class="p">))</span>&#x000A;</div><div class='line' id='LC203'>    <span class="k">return</span> <span class="n">enc</span><span class="p">.</span><span class="nb">hex</span><span class="p">().</span><span class="n">upper</span><span class="p">()</span>&#x000A;</div><div class='line' id='LC204'>&#x000A;</div><div class='line' id='LC205'>&#x000A;</div><div class='line' id='LC206'><span class="k">def</span> <span class="nf">_ckey</span><span class="p">(</span><span class="n">channel_id</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC207'>    <span class="n">ts</span> <span class="o">=</span> <span class="nb">int</span><span class="p">(</span><span class="n">time</span><span class="p">.</span><span class="n">time</span><span class="p">())</span>&#x000A;</div><div class='line' id='LC208'>    <span class="n">guid</span> <span class="o">=</span> <span class="n">os</span><span class="p">.</span><span class="n">urandom</span><span class="p">(</span><span class="mi">16</span><span class="p">).</span><span class="nb">hex</span><span class="p">()</span>&#x000A;</div><div class='line' id='LC209'>    <span class="n">guard</span> <span class="o">=</span> <span class="n">_ck_guard</span><span class="p">(</span><span class="n">ts</span><span class="p">,</span> <span class="n">guid</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC210'>    <span class="n">uid</span> <span class="o">=</span> <span class="n">os</span><span class="p">.</span><span class="n">urandom</span><span class="p">(</span><span class="mi">4</span><span class="p">).</span><span class="nb">hex</span><span class="p">().</span><span class="n">upper</span><span class="p">()</span>&#x000A;</div><div class='line' id='LC211'>    <span class="n">body</span> <span class="o">=</span> <span class="p">(</span><span class="nb">bytes</span><span class="p">.</span><span class="n">fromhex</span><span class="p">(</span><span class="s">'0000004200000004000004d2'</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC212'>            <span class="o">+</span> <span class="n">struct</span><span class="p">.</span><span class="n">pack</span><span class="p">(</span><span class="s">'&gt;I'</span><span class="p">,</span> <span class="n">_CK_PLATFORM</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC213'>            <span class="o">+</span> <span class="n">struct</span><span class="p">.</span><span class="n">pack</span><span class="p">(</span><span class="s">'&gt;I'</span><span class="p">,</span> <span class="mi">0</span><span class="p">)</span> <span class="o">+</span> <span class="n">struct</span><span class="p">.</span><span class="n">pack</span><span class="p">(</span><span class="s">'&gt;I'</span><span class="p">,</span> <span class="n">ts</span><span class="p">)</span> <span class="o">+</span> <span class="n">_lp</span><span class="p">(</span><span class="s">'dcgh'</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC214'>            <span class="o">+</span> <span class="n">_lp</span><span class="p">(</span><span class="s">'_zj1A5Gh6QYcxWjIUGos2w=='</span><span class="p">)</span> <span class="o">+</span> <span class="n">_lp</span><span class="p">(</span><span class="n">_CK_APPVER</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC215'>            <span class="o">+</span> <span class="n">_lp</span><span class="p">(</span><span class="nb">str</span><span class="p">(</span><span class="n">channel_id</span><span class="p">))</span> <span class="o">+</span> <span class="n">_lp</span><span class="p">(</span><span class="n">guid</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC216'>            <span class="o">+</span> <span class="n">struct</span><span class="p">.</span><span class="n">pack</span><span class="p">(</span><span class="s">'&gt;I'</span><span class="p">,</span> <span class="mi">1</span><span class="p">)</span> <span class="o">+</span> <span class="n">struct</span><span class="p">.</span><span class="n">pack</span><span class="p">(</span><span class="s">'&gt;I'</span><span class="p">,</span> <span class="mi">1</span><span class="p">)</span> <span class="o">+</span> <span class="n">_lp</span><span class="p">(</span><span class="n">uid</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC217'>            <span class="o">+</span> <span class="n">_lp</span><span class="p">(</span><span class="s">'nil'</span><span class="p">)</span> <span class="o">+</span> <span class="n">_lp</span><span class="p">(</span><span class="s">'57eab0c4-2c58-44c6-8ae9-dd2757525dc5'</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC218'>            <span class="o">+</span> <span class="n">_lp</span><span class="p">(</span><span class="s">'nil'</span><span class="p">)</span> <span class="o">+</span> <span class="n">_lp</span><span class="p">(</span><span class="s">'v0.1.000'</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC219'>            <span class="o">+</span> <span class="n">_lp</span><span class="p">(</span><span class="s">'com.cctv.yangshipin.app.iphone'</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC220'>            <span class="o">+</span> <span class="n">_lp</span><span class="p">(</span><span class="nb">str</span><span class="p">(</span><span class="n">_CK_PLATFORM</span><span class="p">))</span> <span class="o">+</span> <span class="n">_lp</span><span class="p">(</span><span class="s">'ex_json_bus'</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC221'>            <span class="o">+</span> <span class="n">_lp</span><span class="p">(</span><span class="s">'ex_json_vs'</span><span class="p">)</span> <span class="o">+</span> <span class="n">_lp</span><span class="p">(</span><span class="n">guard</span><span class="p">))</span>&#x000A;</div><div class='line' id='LC222'>    <span class="n">pkt</span> <span class="o">=</span> <span class="nb">bytearray</span><span class="p">(</span><span class="n">struct</span><span class="p">.</span><span class="n">pack</span><span class="p">(</span><span class="s">'&gt;H'</span><span class="p">,</span> <span class="nb">len</span><span class="p">(</span><span class="n">body</span><span class="p">))</span> <span class="o">+</span> <span class="n">body</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC223'>    <span class="n">pkt</span><span class="p">[</span><span class="mi">18</span><span class="p">:</span><span class="mi">22</span><span class="p">]</span> <span class="o">=</span> <span class="n">struct</span><span class="p">.</span><span class="n">pack</span><span class="p">(</span><span class="s">'&gt;I'</span><span class="p">,</span> <span class="n">_cksum</span><span class="p">(</span><span class="nb">bytes</span><span class="p">(</span><span class="n">pkt</span><span class="p">)))</span>&#x000A;</div><div class='line' id='LC224'>    <span class="n">pkt</span> <span class="o">=</span> <span class="nb">bytes</span><span class="p">(</span><span class="n">pkt</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC225'>    <span class="n">enc</span> <span class="o">=</span> <span class="n">_tea_pkt</span><span class="p">(</span><span class="n">pkt</span><span class="p">,</span> <span class="n">_CK_TEA</span><span class="p">)</span> <span class="o">+</span> <span class="n">struct</span><span class="p">.</span><span class="n">pack</span><span class="p">(</span><span class="s">'&gt;I'</span><span class="p">,</span> <span class="n">_cksum</span><span class="p">(</span><span class="n">pkt</span><span class="p">))</span>&#x000A;</div><div class='line' id='LC226'>    <span class="n">enc</span> <span class="o">=</span> <span class="nb">bytes</span><span class="p">(</span><span class="n">a</span> <span class="o">^</span> <span class="n">_CK_XOR</span><span class="p">[</span><span class="n">i</span> <span class="o">&amp;</span> <span class="mi">15</span><span class="p">]</span> <span class="k">for</span> <span class="n">i</span><span class="p">,</span> <span class="n">a</span> <span class="ow">in</span> <span class="nb">enumerate</span><span class="p">(</span><span class="n">enc</span><span class="p">))</span>&#x000A;</div><div class='line' id='LC227'>    <span class="n">b64</span> <span class="o">=</span> <span class="p">(</span><span class="n">base64</span><span class="p">.</span><span class="n">b64encode</span><span class="p">(</span><span class="n">enc</span><span class="p">).</span><span class="n">decode</span><span class="p">()</span>&#x000A;</div><div class='line' id='LC228'>           <span class="p">.</span><span class="n">replace</span><span class="p">(</span><span class="s">'+'</span><span class="p">,</span> <span class="s">'_'</span><span class="p">).</span><span class="n">replace</span><span class="p">(</span><span class="s">'/'</span><span class="p">,</span> <span class="s">'-'</span><span class="p">).</span><span class="n">rstrip</span><span class="p">(</span><span class="s">'='</span><span class="p">))</span>&#x000A;</div><div class='line' id='LC229'>    <span class="k">return</span> <span class="p">{</span><span class="s">'cKey'</span><span class="p">:</span> <span class="s">'--01'</span> <span class="o">+</span> <span class="n">b64</span><span class="p">,</span> <span class="s">'guid'</span><span class="p">:</span> <span class="n">guid</span><span class="p">,</span> <span class="s">'ts'</span><span class="p">:</span> <span class="n">ts</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC230'>            <span class="s">'flowId'</span><span class="p">:</span> <span class="s">'%s_%d'</span> <span class="o">%</span> <span class="p">(</span><span class="n">uuid</span><span class="p">.</span><span class="n">uuid4</span><span class="p">().</span><span class="nb">hex</span><span class="p">.</span><span class="n">upper</span><span class="p">(),</span> <span class="n">_CK_PLATFORM</span><span class="p">)}</span>&#x000A;</div><div class='line' id='LC231'>&#x000A;</div><div class='line' id='LC232'>&#x000A;</div><div class='line' id='LC233'><span class="k">def</span> <span class="nf">_proxies</span><span class="p">():</span>&#x000A;</div><div class='line' id='LC234'>    <span class="k">for</span> <span class="n">k</span> <span class="ow">in</span> <span class="p">(</span><span class="s">'https_proxy'</span><span class="p">,</span> <span class="s">'HTTPS_PROXY'</span><span class="p">,</span> <span class="s">'http_proxy'</span><span class="p">,</span> <span class="s">'HTTP_PROXY'</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC235'>              <span class="s">'all_proxy'</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC236'>        <span class="n">v</span> <span class="o">=</span> <span class="n">os</span><span class="p">.</span><span class="n">environ</span><span class="p">.</span><span class="n">get</span><span class="p">(</span><span class="n">k</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC237'>        <span class="k">if</span> <span class="n">v</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC238'>            <span class="k">return</span> <span class="p">{</span><span class="s">'http'</span><span class="p">:</span> <span class="n">v</span><span class="p">,</span> <span class="s">'https'</span><span class="p">:</span> <span class="n">v</span><span class="p">}</span>&#x000A;</div><div class='line' id='LC239'>    <span class="k">for</span> <span class="n">p</span> <span class="ow">in</span> <span class="p">(</span><span class="s">'files/site_proxy.txt'</span><span class="p">,</span> <span class="s">'site_proxy.txt'</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC240'>              <span class="s">'/data/data/com.fongmi.android.tv/files/site_proxy.txt'</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC241'>        <span class="k">try</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC242'>            <span class="n">v</span> <span class="o">=</span> <span class="nb">open</span><span class="p">(</span><span class="n">p</span><span class="p">).</span><span class="n">read</span><span class="p">().</span><span class="n">strip</span><span class="p">()</span>&#x000A;</div><div class='line' id='LC243'>            <span class="k">if</span> <span class="n">v</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC244'>                <span class="k">return</span> <span class="p">{</span><span class="s">'http'</span><span class="p">:</span> <span class="n">v</span><span class="p">,</span> <span class="s">'https'</span><span class="p">:</span> <span class="n">v</span><span class="p">}</span>&#x000A;</div><div class='line' id='LC245'>        <span class="k">except</span> <span class="nb">Exception</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC246'>            <span class="k">pass</span>&#x000A;</div><div class='line' id='LC247'>    <span class="k">return</span> <span class="bp">None</span>&#x000A;</div><div class='line' id='LC248'>&#x000A;</div><div class='line' id='LC249'>&#x000A;</div><div class='line' id='LC250'><span class="k">def</span> <span class="nf">_get</span><span class="p">(</span><span class="n">url</span><span class="p">,</span> <span class="n">headers</span><span class="p">,</span> <span class="n">timeout</span><span class="o">=</span><span class="mi">8</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC251'>    <span class="k">try</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC252'>        <span class="kn">import</span> <span class="nn">requests</span>&#x000A;</div><div class='line' id='LC253'>        <span class="n">r</span> <span class="o">=</span> <span class="n">requests</span><span class="p">.</span><span class="n">get</span><span class="p">(</span><span class="n">url</span><span class="p">,</span> <span class="n">headers</span><span class="o">=</span><span class="n">headers</span><span class="p">,</span> <span class="n">proxies</span><span class="o">=</span><span class="n">_proxies</span><span class="p">(),</span>&#x000A;</div><div class='line' id='LC254'>                         <span class="n">timeout</span><span class="o">=</span><span class="n">timeout</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC255'>        <span class="k">return</span> <span class="n">r</span><span class="p">.</span><span class="n">status_code</span><span class="p">,</span> <span class="n">r</span><span class="p">.</span><span class="n">text</span>&#x000A;</div><div class='line' id='LC256'>    <span class="k">except</span> <span class="nb">ImportError</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC257'>        <span class="k">pass</span>&#x000A;</div><div class='line' id='LC258'>    <span class="kn">import</span> <span class="nn">urllib.request</span><span class="p">,</span> <span class="n">urllib</span><span class="p">.</span><span class="n">error</span>&#x000A;</div><div class='line' id='LC259'>    <span class="n">req</span> <span class="o">=</span> <span class="n">urllib</span><span class="p">.</span><span class="n">request</span><span class="p">.</span><span class="n">Request</span><span class="p">(</span><span class="n">url</span><span class="p">,</span> <span class="n">headers</span><span class="o">=</span><span class="n">headers</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC260'>    <span class="n">px</span> <span class="o">=</span> <span class="n">_proxies</span><span class="p">()</span>&#x000A;</div><div class='line' id='LC261'>    <span class="n">opener</span> <span class="o">=</span> <span class="p">(</span><span class="n">urllib</span><span class="p">.</span><span class="n">request</span><span class="p">.</span><span class="n">build_opener</span><span class="p">(</span><span class="n">urllib</span><span class="p">.</span><span class="n">request</span><span class="p">.</span><span class="n">ProxyHandler</span><span class="p">(</span><span class="n">px</span><span class="p">))</span>&#x000A;</div><div class='line' id='LC262'>              <span class="k">if</span> <span class="n">px</span> <span class="k">else</span> <span class="n">urllib</span><span class="p">.</span><span class="n">request</span><span class="p">.</span><span class="n">build_opener</span><span class="p">())</span>&#x000A;</div><div class='line' id='LC263'>    <span class="k">try</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC264'>        <span class="k">with</span> <span class="n">opener</span><span class="p">.</span><span class="nb">open</span><span class="p">(</span><span class="n">req</span><span class="p">,</span> <span class="n">timeout</span><span class="o">=</span><span class="n">timeout</span><span class="p">)</span> <span class="k">as</span> <span class="n">resp</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC265'>            <span class="k">return</span> <span class="n">resp</span><span class="p">.</span><span class="n">status</span><span class="p">,</span> <span class="n">resp</span><span class="p">.</span><span class="n">read</span><span class="p">().</span><span class="n">decode</span><span class="p">(</span><span class="s">'utf-8'</span><span class="p">,</span> <span class="s">'ignore'</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC266'>    <span class="k">except</span> <span class="n">urllib</span><span class="p">.</span><span class="n">error</span><span class="p">.</span><span class="n">HTTPError</span> <span class="k">as</span> <span class="n">e</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC267'>        <span class="k">return</span> <span class="n">e</span><span class="p">.</span><span class="n">code</span><span class="p">,</span> <span class="n">e</span><span class="p">.</span><span class="n">read</span><span class="p">().</span><span class="n">decode</span><span class="p">(</span><span class="s">'utf-8'</span><span class="p">,</span> <span class="s">'ignore'</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC268'>&#x000A;</div><div class='line' id='LC269'>&#x000A;</div><div class='line' id='LC270'><span class="n">_BK_H264</span> <span class="o">=</span> <span class="n">base64</span><span class="p">.</span><span class="n">b64encode</span><span class="p">(</span><span class="sa">b</span><span class="s">'H(30:1080,60:1080|30:1080,60:1080)'</span><span class="p">).</span><span class="n">decode</span><span class="p">()</span>&#x000A;</div><div class='line' id='LC271'>&#x000A;</div><div class='line' id='LC272'>&#x000A;</div><div class='line' id='LC273'><span class="n">_CDN_HOSTS</span> <span class="o">=</span> <span class="p">(</span><span class="s">'hlsliveali-cdn.ysp.cctv.cn'</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC274'>              <span class="s">'bkhlsliveali-cdn.ysp.cctv.cn'</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC275'>              <span class="s">'live-dtocnc-cdn.ysp.cctv.cn'</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC276'>              <span class="s">'bklive-dtocnc-cdn.ysp.cctv.cn'</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC277'>              <span class="s">'outlivecloud-cdn.ysp.cctv.cn'</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC278'>              <span class="s">'bkoutlivecloud-cdn.ysp.cctv.cn'</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC279'><span class="n">_DEFAULT_HOST</span> <span class="o">=</span> <span class="s">'outlivecloud-cdn.ysp.cctv.cn'</span>&#x000A;</div><div class='line' id='LC280'>&#x000A;</div><div class='line' id='LC281'>&#x000A;</div><div class='line' id='LC282'><span class="k">def</span> <span class="nf">bk_playurl</span><span class="p">(</span><span class="n">cnlid</span><span class="p">,</span> <span class="n">pid</span><span class="p">,</span> <span class="n">defn</span><span class="o">=</span><span class="s">'fhd'</span><span class="p">,</span> <span class="n">best_host</span><span class="o">=</span><span class="s">''</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC283'>    <span class="n">t</span> <span class="o">=</span> <span class="n">_ckey</span><span class="p">(</span><span class="n">cnlid</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC284'>    <span class="n">q</span> <span class="o">=</span> <span class="n">urlencode</span><span class="p">({</span>&#x000A;</div><div class='line' id='LC285'>        <span class="s">'atime'</span><span class="p">:</span> <span class="s">'120'</span><span class="p">,</span> <span class="s">'livepid'</span><span class="p">:</span> <span class="n">pid</span><span class="p">,</span> <span class="s">'cnlid'</span><span class="p">:</span> <span class="n">cnlid</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC286'>        <span class="s">'appVer'</span><span class="p">:</span> <span class="n">_CK_APPVER</span><span class="p">,</span> <span class="s">'app_version'</span><span class="p">:</span> <span class="s">'300090'</span><span class="p">,</span> <span class="s">'caplv'</span><span class="p">:</span> <span class="s">'1'</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC287'>        <span class="s">'cmd'</span><span class="p">:</span> <span class="s">'2'</span><span class="p">,</span> <span class="s">'defn'</span><span class="p">:</span> <span class="n">defn</span><span class="p">,</span> <span class="s">'device'</span><span class="p">:</span> <span class="s">'iPhone'</span><span class="p">,</span> <span class="s">'encryptVer'</span><span class="p">:</span> <span class="s">'4.2'</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC288'>        <span class="s">'getpreviewinfo'</span><span class="p">:</span> <span class="s">'0'</span><span class="p">,</span> <span class="s">'hevclv'</span><span class="p">:</span> <span class="s">'0'</span><span class="p">,</span> <span class="s">'lang'</span><span class="p">:</span> <span class="s">'zh-Hans_CN'</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC289'>        <span class="s">'livequeue'</span><span class="p">:</span> <span class="s">'0'</span><span class="p">,</span> <span class="s">'logintype'</span><span class="p">:</span> <span class="s">'1'</span><span class="p">,</span> <span class="s">'nettype'</span><span class="p">:</span> <span class="s">'1'</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC290'>        <span class="s">'newnettype'</span><span class="p">:</span> <span class="s">'1'</span><span class="p">,</span> <span class="s">'newplatform'</span><span class="p">:</span> <span class="nb">str</span><span class="p">(</span><span class="n">_CK_PLATFORM</span><span class="p">),</span>&#x000A;</div><div class='line' id='LC291'>        <span class="s">'platform'</span><span class="p">:</span> <span class="nb">str</span><span class="p">(</span><span class="n">_CK_PLATFORM</span><span class="p">),</span> <span class="s">'sdtfrom'</span><span class="p">:</span> <span class="s">'v3021'</span><span class="p">,</span> <span class="s">'spacode'</span><span class="p">:</span> <span class="s">'23'</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC292'>        <span class="s">'spaudio'</span><span class="p">:</span> <span class="s">'1'</span><span class="p">,</span> <span class="s">'spdemuxer'</span><span class="p">:</span> <span class="s">'6'</span><span class="p">,</span> <span class="s">'spdrm'</span><span class="p">:</span> <span class="s">'2'</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC293'>        <span class="s">'spdynamicrange'</span><span class="p">:</span> <span class="s">'1'</span><span class="p">,</span> <span class="s">'spflv'</span><span class="p">:</span> <span class="s">'1'</span><span class="p">,</span> <span class="s">'spflvaudio'</span><span class="p">:</span> <span class="s">'1'</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC294'>        <span class="s">'sphdrfps'</span><span class="p">:</span> <span class="s">'60'</span><span class="p">,</span> <span class="s">'sphttps'</span><span class="p">:</span> <span class="s">'1'</span><span class="p">,</span> <span class="s">'spvcode'</span><span class="p">:</span> <span class="n">_BK_H264</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC295'>        <span class="s">'spvideo'</span><span class="p">:</span> <span class="s">'4'</span><span class="p">,</span> <span class="s">'stream'</span><span class="p">:</span> <span class="s">'1'</span><span class="p">,</span> <span class="s">'system'</span><span class="p">:</span> <span class="s">'1'</span><span class="p">,</span> <span class="s">'sysver'</span><span class="p">:</span> <span class="s">'ios18.2.1'</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC296'>        <span class="s">'uhd_flag'</span><span class="p">:</span> <span class="s">'0'</span><span class="p">,</span> <span class="s">'cKey'</span><span class="p">:</span> <span class="n">t</span><span class="p">[</span><span class="s">'cKey'</span><span class="p">],</span> <span class="s">'guid'</span><span class="p">:</span> <span class="n">t</span><span class="p">[</span><span class="s">'guid'</span><span class="p">],</span>&#x000A;</div><div class='line' id='LC297'>        <span class="s">'fntick'</span><span class="p">:</span> <span class="nb">str</span><span class="p">(</span><span class="n">t</span><span class="p">[</span><span class="s">'ts'</span><span class="p">]),</span> <span class="s">'flowid'</span><span class="p">:</span> <span class="n">t</span><span class="p">[</span><span class="s">'flowId'</span><span class="p">],</span> <span class="s">'playbacktime'</span><span class="p">:</span> <span class="s">'0'</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC298'>    <span class="p">})</span>&#x000A;</div><div class='line' id='LC299'>    <span class="n">code</span><span class="p">,</span> <span class="n">text</span> <span class="o">=</span> <span class="n">_get</span><span class="p">(</span><span class="s">'https://bkliveinfo.ysp.cctv.cn/?'</span> <span class="o">+</span> <span class="n">q</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC300'>                      <span class="p">{</span><span class="s">'User-Agent'</span><span class="p">:</span> <span class="s">'qqlive'</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC301'>                       <span class="s">'Accept'</span><span class="p">:</span> <span class="s">'application/json'</span><span class="p">})</span>&#x000A;</div><div class='line' id='LC302'>    <span class="k">if</span> <span class="n">code</span> <span class="o">&lt;</span> <span class="mi">200</span> <span class="ow">or</span> <span class="n">code</span> <span class="o">&gt;=</span> <span class="mi">300</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC303'>        <span class="k">raise</span> <span class="nb">Exception</span><span class="p">(</span><span class="s">'bk HTTP %s'</span> <span class="o">%</span> <span class="n">code</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC304'>    <span class="n">p</span> <span class="o">=</span> <span class="n">json</span><span class="p">.</span><span class="n">loads</span><span class="p">(</span><span class="n">text</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC305'>    <span class="k">if</span> <span class="nb">int</span><span class="p">(</span><span class="n">p</span><span class="p">.</span><span class="n">get</span><span class="p">(</span><span class="s">'iretcode'</span><span class="p">,</span> <span class="o">-</span><span class="mi">1</span><span class="p">))</span> <span class="o">!=</span> <span class="mi">0</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC306'>        <span class="k">raise</span> <span class="nb">Exception</span><span class="p">(</span><span class="s">'iretcode=%s %s'</span>&#x000A;</div><div class='line' id='LC307'>                        <span class="o">%</span> <span class="p">(</span><span class="n">p</span><span class="p">.</span><span class="n">get</span><span class="p">(</span><span class="s">'iretcode'</span><span class="p">),</span> <span class="n">p</span><span class="p">.</span><span class="n">get</span><span class="p">(</span><span class="s">'errinfo'</span><span class="p">,</span> <span class="s">''</span><span class="p">)))</span>&#x000A;</div><div class='line' id='LC308'>    <span class="n">urls</span> <span class="o">=</span> <span class="p">[]</span>&#x000A;</div><div class='line' id='LC309'>    <span class="k">if</span> <span class="n">p</span><span class="p">.</span><span class="n">get</span><span class="p">(</span><span class="s">'playurl'</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC310'>        <span class="n">urls</span><span class="p">.</span><span class="n">append</span><span class="p">(</span><span class="n">p</span><span class="p">[</span><span class="s">'playurl'</span><span class="p">])</span>&#x000A;</div><div class='line' id='LC311'>    <span class="n">bu</span> <span class="o">=</span> <span class="n">p</span><span class="p">.</span><span class="n">get</span><span class="p">(</span><span class="s">'backurl_list'</span><span class="p">)</span> <span class="ow">or</span> <span class="n">p</span><span class="p">.</span><span class="n">get</span><span class="p">(</span><span class="s">'backurlList'</span><span class="p">)</span> <span class="ow">or</span> <span class="n">p</span><span class="p">.</span><span class="n">get</span><span class="p">(</span><span class="s">'backurl'</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC312'>    <span class="k">if</span> <span class="nb">isinstance</span><span class="p">(</span><span class="n">bu</span><span class="p">,</span> <span class="nb">list</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC313'>        <span class="k">for</span> <span class="n">it</span> <span class="ow">in</span> <span class="n">bu</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC314'>            <span class="n">urls</span><span class="p">.</span><span class="n">append</span><span class="p">(</span><span class="n">it</span> <span class="k">if</span> <span class="nb">isinstance</span><span class="p">(</span><span class="n">it</span><span class="p">,</span> <span class="nb">str</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC315'>                        <span class="k">else</span> <span class="p">(</span><span class="n">it</span><span class="p">.</span><span class="n">get</span><span class="p">(</span><span class="s">'url'</span><span class="p">)</span> <span class="ow">or</span> <span class="n">it</span><span class="p">.</span><span class="n">get</span><span class="p">(</span><span class="s">'playurl'</span><span class="p">)</span> <span class="ow">or</span> <span class="s">''</span><span class="p">))</span>&#x000A;</div><div class='line' id='LC316'>    <span class="k">elif</span> <span class="nb">isinstance</span><span class="p">(</span><span class="n">bu</span><span class="p">,</span> <span class="nb">str</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC317'>        <span class="n">urls</span> <span class="o">+=</span> <span class="p">[</span><span class="n">x</span> <span class="k">for</span> <span class="n">x</span> <span class="ow">in</span> <span class="n">re</span><span class="p">.</span><span class="n">split</span><span class="p">(</span><span class="sa">r</span><span class="s">'[;,]'</span><span class="p">,</span> <span class="n">bu</span><span class="p">)</span> <span class="k">if</span> <span class="n">x</span><span class="p">.</span><span class="n">strip</span><span class="p">()]</span>&#x000A;</div><div class='line' id='LC318'>    <span class="n">urls</span> <span class="o">=</span> <span class="p">[</span><span class="n">u</span> <span class="k">for</span> <span class="n">u</span> <span class="ow">in</span> <span class="nb">dict</span><span class="p">.</span><span class="n">fromkeys</span><span class="p">(</span><span class="n">urls</span><span class="p">)</span> <span class="k">if</span> <span class="n">u</span> <span class="ow">and</span> <span class="s">'.cctv.'</span> <span class="ow">in</span> <span class="n">u</span><span class="p">]</span>&#x000A;</div><div class='line' id='LC319'>    <span class="k">if</span> <span class="ow">not</span> <span class="n">urls</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC320'>        <span class="k">raise</span> <span class="nb">Exception</span><span class="p">(</span><span class="s">'no playurl'</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC321'>    <span class="c1"># 只拼一条签名线直接回, 不自测: 签名路径段=vkey, 国内 bk 回</span>&#x000A;</div><div class='line' id='LC322'>    <span class="c1"># 裸路径403, 插入 vkey 即签名线。域名用上次胜出的 best_host,</span>&#x000A;</div><div class='line' id='LC323'>    <span class="c1"># 没有/不认用 outlivecloud。不再六域名互换生成候选逐条自测</span>&#x000A;</div><div class='line' id='LC324'>    <span class="c1"># ——并行强自测把出口锤封全403(02:25 手机日志)。</span>&#x000A;</div><div class='line' id='LC325'>    <span class="n">vkey</span> <span class="o">=</span> <span class="nb">str</span><span class="p">(</span><span class="n">p</span><span class="p">.</span><span class="n">get</span><span class="p">(</span><span class="s">'vkey'</span><span class="p">)</span> <span class="ow">or</span> <span class="s">''</span><span class="p">).</span><span class="n">strip</span><span class="p">(</span><span class="s">'/'</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC326'>    <span class="n">url</span> <span class="o">=</span> <span class="n">urls</span><span class="p">[</span><span class="mi">0</span><span class="p">]</span>&#x000A;</div><div class='line' id='LC327'>    <span class="k">if</span> <span class="n">vkey</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC328'>        <span class="kn">from</span> <span class="nn">urllib.parse</span> <span class="kn">import</span> <span class="n">urlparse</span>&#x000A;</div><div class='line' id='LC329'>        <span class="n">fname</span> <span class="o">=</span> <span class="s">''</span>&#x000A;</div><div class='line' id='LC330'>        <span class="k">for</span> <span class="n">u</span> <span class="ow">in</span> <span class="n">urls</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC331'>            <span class="n">parts</span> <span class="o">=</span> <span class="p">[</span><span class="n">x</span> <span class="k">for</span> <span class="n">x</span> <span class="ow">in</span> <span class="n">urlparse</span><span class="p">(</span><span class="n">u</span><span class="p">).</span><span class="n">path</span><span class="p">.</span><span class="n">split</span><span class="p">(</span><span class="s">'/'</span><span class="p">)</span> <span class="k">if</span> <span class="n">x</span><span class="p">]</span>&#x000A;</div><div class='line' id='LC332'>            <span class="k">if</span> <span class="n">parts</span> <span class="ow">and</span> <span class="n">parts</span><span class="p">[</span><span class="o">-</span><span class="mi">1</span><span class="p">].</span><span class="n">endswith</span><span class="p">(</span><span class="s">'.m3u8'</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC333'>                <span class="n">fname</span> <span class="o">=</span> <span class="n">parts</span><span class="p">[</span><span class="o">-</span><span class="mi">1</span><span class="p">]</span>&#x000A;</div><div class='line' id='LC334'>                <span class="k">break</span>&#x000A;</div><div class='line' id='LC335'>        <span class="k">if</span> <span class="n">fname</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC336'>            <span class="n">host</span> <span class="o">=</span> <span class="n">best_host</span> <span class="k">if</span> <span class="n">best_host</span> <span class="ow">in</span> <span class="n">_CDN_HOSTS</span> <span class="k">else</span> <span class="n">_DEFAULT_HOST</span>&#x000A;</div><div class='line' id='LC337'>            <span class="n">url</span> <span class="o">=</span> <span class="s">'https://%s/%s/%s'</span> <span class="o">%</span> <span class="p">(</span><span class="n">host</span><span class="p">,</span> <span class="n">vkey</span><span class="p">,</span> <span class="n">fname</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC338'>    <span class="c1"># CDN 认 bk 回的 http_header（UID+qqlive），不带分片/重拉403</span>&#x000A;</div><div class='line' id='LC339'>    <span class="n">hdr</span> <span class="o">=</span> <span class="n">p</span><span class="p">.</span><span class="n">get</span><span class="p">(</span><span class="s">'http_header'</span><span class="p">)</span> <span class="ow">or</span> <span class="p">{}</span>&#x000A;</div><div class='line' id='LC340'>    <span class="n">header</span> <span class="o">=</span> <span class="p">{</span><span class="nb">str</span><span class="p">(</span><span class="n">k</span><span class="p">):</span> <span class="nb">str</span><span class="p">(</span><span class="n">v</span><span class="p">)</span> <span class="k">for</span> <span class="n">k</span><span class="p">,</span> <span class="n">v</span> <span class="ow">in</span> <span class="n">hdr</span><span class="p">.</span><span class="n">items</span><span class="p">()</span> <span class="k">if</span> <span class="n">v</span><span class="p">}</span>&#x000A;</div><div class='line' id='LC341'>    <span class="n">header</span><span class="p">.</span><span class="n">setdefault</span><span class="p">(</span><span class="s">'User-Agent'</span><span class="p">,</span> <span class="s">'qqlive'</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC342'>    <span class="k">return</span> <span class="n">url</span><span class="p">,</span> <span class="n">header</span>&#x000A;</div><div class='line' id='LC343'>&#x000A;</div><div class='line' id='LC344'>&#x000A;</div><div class='line' id='LC345'><span class="n">_CACHE_FILE</span> <span class="o">=</span> <span class="n">os</span><span class="p">.</span><span class="n">path</span><span class="p">.</span><span class="n">join</span><span class="p">(</span><span class="n">os</span><span class="p">.</span><span class="n">path</span><span class="p">.</span><span class="n">dirname</span><span class="p">(</span><span class="n">os</span><span class="p">.</span><span class="n">path</span><span class="p">.</span><span class="n">abspath</span><span class="p">(</span><span class="n">__file__</span><span class="p">)),</span>&#x000A;</div><div class='line' id='LC346'>                           <span class="s">'yangshipin_cache.json'</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC347'>&#x000A;</div><div class='line' id='LC348'>&#x000A;</div><div class='line' id='LC349'><span class="k">def</span> <span class="nf">_best_host</span><span class="p">():</span>&#x000A;</div><div class='line' id='LC350'>    <span class="c1"># 只读旧版缓存里上次胜出的域名, 不写缓存、不自测</span>&#x000A;</div><div class='line' id='LC351'>    <span class="k">try</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC352'>        <span class="k">return</span> <span class="n">json</span><span class="p">.</span><span class="n">load</span><span class="p">(</span><span class="nb">open</span><span class="p">(</span><span class="n">_CACHE_FILE</span><span class="p">)).</span><span class="n">get</span><span class="p">(</span><span class="s">'best_host'</span><span class="p">,</span> <span class="s">''</span><span class="p">)</span> <span class="ow">or</span> <span class="s">''</span>&#x000A;</div><div class='line' id='LC353'>    <span class="k">except</span> <span class="nb">Exception</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC354'>        <span class="k">return</span> <span class="s">''</span>&#x000A;</div><div class='line' id='LC355'>&#x000A;</div><div class='line' id='LC356'>&#x000A;</div><div class='line' id='LC357'><span class="k">def</span> <span class="nf">play</span><span class="p">(</span><span class="n">params</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC358'>    <span class="n">q</span> <span class="o">=</span> <span class="n">parse_qs</span><span class="p">(</span><span class="n">params</span> <span class="ow">or</span> <span class="s">''</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC359'>    <span class="n">slug</span> <span class="o">=</span> <span class="p">(</span><span class="n">q</span><span class="p">.</span><span class="n">get</span><span class="p">(</span><span class="s">'id'</span><span class="p">)</span> <span class="ow">or</span> <span class="p">[</span><span class="s">'cctv1'</span><span class="p">])[</span><span class="mi">0</span><span class="p">].</span><span class="n">strip</span><span class="p">().</span><span class="n">lower</span><span class="p">()</span>&#x000A;</div><div class='line' id='LC360'>    <span class="n">c</span> <span class="o">=</span> <span class="n">CHAN</span><span class="p">.</span><span class="n">get</span><span class="p">(</span><span class="n">slug</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC361'>    <span class="k">if</span> <span class="ow">not</span> <span class="n">c</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC362'>        <span class="k">raise</span> <span class="nb">Exception</span><span class="p">(</span><span class="s">'不支持的频道 '</span> <span class="o">+</span> <span class="n">slug</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC363'>    <span class="n">defn</span> <span class="o">=</span> <span class="p">(</span><span class="n">q</span><span class="p">.</span><span class="n">get</span><span class="p">(</span><span class="s">'defn'</span><span class="p">)</span> <span class="ow">or</span> <span class="p">[</span><span class="n">c</span><span class="p">[</span><span class="mi">4</span><span class="p">]])[</span><span class="mi">0</span><span class="p">].</span><span class="n">strip</span><span class="p">().</span><span class="n">lower</span><span class="p">()</span>&#x000A;</div><div class='line' id='LC364'>    <span class="c1"># 一次 bk, 一条签名线直回。不自测、不降档重试: 出口被封时</span>&#x000A;</div><div class='line' id='LC365'>    <span class="c1"># 播放器拉列表会403, 等封解/换出口, 别反复切台锤 CDN。</span>&#x000A;</div><div class='line' id='LC366'>    <span class="k">try</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC367'>        <span class="n">url</span><span class="p">,</span> <span class="n">header</span> <span class="o">=</span> <span class="n">bk_playurl</span><span class="p">(</span><span class="n">c</span><span class="p">[</span><span class="mi">2</span><span class="p">],</span> <span class="n">c</span><span class="p">[</span><span class="mi">3</span><span class="p">],</span> <span class="n">defn</span><span class="p">,</span> <span class="n">_best_host</span><span class="p">())</span>&#x000A;</div><div class='line' id='LC368'>    <span class="k">except</span> <span class="nb">Exception</span> <span class="k">as</span> <span class="n">e</span><span class="p">:</span>&#x000A;</div><div class='line' id='LC369'>        <span class="k">raise</span> <span class="nb">Exception</span><span class="p">(</span><span class="s">'央视频取流失败 %s: %s'</span> <span class="o">%</span> <span class="p">(</span><span class="n">c</span><span class="p">[</span><span class="mi">1</span><span class="p">],</span> <span class="n">e</span><span class="p">))</span>&#x000A;</div><div class='line' id='LC370'>    <span class="k">return</span> <span class="p">{</span><span class="s">'url'</span><span class="p">:</span> <span class="n">url</span><span class="p">,</span> <span class="s">'header'</span><span class="p">:</span> <span class="n">header</span><span class="p">}</span>&#x000A;</div><div class='line' id='LC371'>&#x000A;</div><div class='line' id='LC372'>&#x000A;</div><div class='line' id='LC373'><span class="k">def</span> <span class="nf">channels</span><span class="p">():</span>&#x000A;</div><div class='line' id='LC374'>    <span class="k">return</span> <span class="p">[{</span><span class="s">'name'</span><span class="p">:</span> <span class="n">c</span><span class="p">[</span><span class="mi">1</span><span class="p">],</span> <span class="s">'params'</span><span class="p">:</span> <span class="s">'id='</span> <span class="o">+</span> <span class="n">c</span><span class="p">[</span><span class="mi">0</span><span class="p">]}</span> <span class="k">for</span> <span class="n">c</span> <span class="ow">in</span> <span class="n">CHANNELS</span><span class="p">]</span>&#x000A;</div><div class='line' id='LC375'>&#x000A;</div><div class='line' id='LC376'>&#x000A;</div><div class='line' id='LC377'><span class="k">class</span> <span class="nc">Spider</span><span class="p">(</span><span class="n">BaseSpider</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC378'>    <span class="k">def</span> <span class="nf">getName</span><span class="p">(</span><span class="bp">self</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC379'>        <span class="k">return</span> <span class="s">'央视频'</span>&#x000A;</div><div class='line' id='LC380'>&#x000A;</div><div class='line' id='LC381'>    <span class="k">def</span> <span class="nf">init</span><span class="p">(</span><span class="bp">self</span><span class="p">,</span> <span class="n">extend</span><span class="o">=</span><span class="s">''</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC382'>        <span class="k">pass</span>&#x000A;</div><div class='line' id='LC383'>&#x000A;</div><div class='line' id='LC384'>    <span class="k">def</span> <span class="nf">homeContent</span><span class="p">(</span><span class="bp">self</span><span class="p">,</span> <span class="nb">filter</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC385'>        <span class="k">return</span> <span class="p">{</span><span class="s">'class'</span><span class="p">:</span> <span class="p">[{</span><span class="s">'type_id'</span><span class="p">:</span> <span class="n">g</span><span class="p">,</span> <span class="s">'type_name'</span><span class="p">:</span> <span class="n">g</span><span class="p">}</span>&#x000A;</div><div class='line' id='LC386'>                          <span class="k">for</span> <span class="n">g</span> <span class="ow">in</span> <span class="p">(</span><span class="s">'央视'</span><span class="p">,</span> <span class="s">'卫视'</span><span class="p">,</span> <span class="s">'其他'</span><span class="p">)],</span> <span class="s">'list'</span><span class="p">:</span> <span class="p">[]}</span>&#x000A;</div><div class='line' id='LC387'>&#x000A;</div><div class='line' id='LC388'>    <span class="k">def</span> <span class="nf">categoryContent</span><span class="p">(</span><span class="bp">self</span><span class="p">,</span> <span class="n">tid</span><span class="p">,</span> <span class="n">pg</span><span class="p">,</span> <span class="nb">filter</span><span class="p">,</span> <span class="n">extend</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC389'>        <span class="n">vods</span> <span class="o">=</span> <span class="p">[{</span><span class="s">'vod_id'</span><span class="p">:</span> <span class="n">c</span><span class="p">[</span><span class="mi">0</span><span class="p">],</span> <span class="s">'vod_name'</span><span class="p">:</span> <span class="n">c</span><span class="p">[</span><span class="mi">1</span><span class="p">],</span> <span class="s">'vod_pic'</span><span class="p">:</span> <span class="s">''</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC390'>                 <span class="s">'vod_remarks'</span><span class="p">:</span> <span class="s">'直播'</span><span class="p">}</span>&#x000A;</div><div class='line' id='LC391'>                <span class="k">for</span> <span class="n">c</span> <span class="ow">in</span> <span class="n">CHANNELS</span> <span class="k">if</span> <span class="n">c</span><span class="p">[</span><span class="mi">5</span><span class="p">]</span> <span class="o">==</span> <span class="n">tid</span><span class="p">]</span>&#x000A;</div><div class='line' id='LC392'>        <span class="k">return</span> <span class="p">{</span><span class="s">'list'</span><span class="p">:</span> <span class="n">vods</span><span class="p">,</span> <span class="s">'page'</span><span class="p">:</span> <span class="mi">1</span><span class="p">,</span> <span class="s">'pagecount'</span><span class="p">:</span> <span class="mi">1</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC393'>                <span class="s">'limit'</span><span class="p">:</span> <span class="nb">len</span><span class="p">(</span><span class="n">vods</span><span class="p">),</span> <span class="s">'total'</span><span class="p">:</span> <span class="nb">len</span><span class="p">(</span><span class="n">vods</span><span class="p">)}</span>&#x000A;</div><div class='line' id='LC394'>&#x000A;</div><div class='line' id='LC395'>    <span class="k">def</span> <span class="nf">detailContent</span><span class="p">(</span><span class="bp">self</span><span class="p">,</span> <span class="n">ids</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC396'>        <span class="n">c</span> <span class="o">=</span> <span class="n">CHAN</span><span class="p">.</span><span class="n">get</span><span class="p">(</span><span class="n">ids</span><span class="p">[</span><span class="mi">0</span><span class="p">])</span>&#x000A;</div><div class='line' id='LC397'>        <span class="n">name</span> <span class="o">=</span> <span class="n">c</span><span class="p">[</span><span class="mi">1</span><span class="p">]</span> <span class="k">if</span> <span class="n">c</span> <span class="k">else</span> <span class="n">ids</span><span class="p">[</span><span class="mi">0</span><span class="p">]</span>&#x000A;</div><div class='line' id='LC398'>        <span class="k">return</span> <span class="p">{</span><span class="s">'list'</span><span class="p">:</span> <span class="p">[{</span><span class="s">'vod_id'</span><span class="p">:</span> <span class="n">ids</span><span class="p">[</span><span class="mi">0</span><span class="p">],</span> <span class="s">'vod_name'</span><span class="p">:</span> <span class="n">name</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC399'>                          <span class="s">'vod_play_from'</span><span class="p">:</span> <span class="s">'央视频'</span><span class="p">,</span>&#x000A;</div><div class='line' id='LC400'>                          <span class="s">'vod_play_url'</span><span class="p">:</span> <span class="n">name</span> <span class="o">+</span> <span class="s">'$'</span> <span class="o">+</span> <span class="n">ids</span><span class="p">[</span><span class="mi">0</span><span class="p">]}]}</span>&#x000A;</div><div class='line' id='LC401'>&#x000A;</div><div class='line' id='LC402'>    <span class="k">def</span> <span class="nf">searchContent</span><span class="p">(</span><span class="bp">self</span><span class="p">,</span> <span class="n">key</span><span class="p">,</span> <span class="n">quick</span><span class="p">,</span> <span class="n">pg</span><span class="o">=</span><span class="s">'1'</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC403'>        <span class="k">return</span> <span class="p">{</span><span class="s">'list'</span><span class="p">:</span> <span class="p">[{</span><span class="s">'vod_id'</span><span class="p">:</span> <span class="n">c</span><span class="p">[</span><span class="mi">0</span><span class="p">],</span> <span class="s">'vod_name'</span><span class="p">:</span> <span class="n">c</span><span class="p">[</span><span class="mi">1</span><span class="p">]}</span>&#x000A;</div><div class='line' id='LC404'>                         <span class="k">for</span> <span class="n">c</span> <span class="ow">in</span> <span class="n">CHANNELS</span> <span class="k">if</span> <span class="n">key</span><span class="p">.</span><span class="n">lower</span><span class="p">()</span> <span class="ow">in</span> <span class="n">c</span><span class="p">[</span><span class="mi">1</span><span class="p">].</span><span class="n">lower</span><span class="p">()]}</span>&#x000A;</div><div class='line' id='LC405'>&#x000A;</div><div class='line' id='LC406'>    <span class="k">def</span> <span class="nf">playerContent</span><span class="p">(</span><span class="bp">self</span><span class="p">,</span> <span class="n">flag</span><span class="p">,</span> <span class="nb">id</span><span class="p">,</span> <span class="n">vipFlags</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC407'>        <span class="n">r</span> <span class="o">=</span> <span class="n">play</span><span class="p">(</span><span class="s">'id='</span> <span class="o">+</span> <span class="nb">id</span><span class="p">)</span>&#x000A;</div><div class='line' id='LC408'>        <span class="k">return</span> <span class="p">{</span><span class="s">'parse'</span><span class="p">:</span> <span class="mi">0</span><span class="p">,</span> <span class="s">'jx'</span><span class="p">:</span> <span class="mi">0</span><span class="p">,</span> <span class="s">'playUrl'</span><span class="p">:</span> <span class="s">''</span><span class="p">,</span> <span class="s">'url'</span><span class="p">:</span> <span class="n">r</span><span class="p">[</span><span class="s">'url'</span><span class="p">],</span>&#x000A;</div><div class='line' id='LC409'>                <span class="s">'header'</span><span class="p">:</span> <span class="n">r</span><span class="p">[</span><span class="s">'header'</span><span class="p">]}</span>&#x000A;</div><div class='line' id='LC410'>&#x000A;</div><div class='line' id='LC411'>    <span class="k">def</span> <span class="nf">liveContent</span><span class="p">(</span><span class="bp">self</span><span class="p">,</span> <span class="n">url</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC412'>        <span class="k">return</span> <span class="s">''</span>&#x000A;</div><div class='line' id='LC413'>&#x000A;</div><div class='line' id='LC414'>    <span class="k">def</span> <span class="nf">isVideoFormat</span><span class="p">(</span><span class="bp">self</span><span class="p">,</span> <span class="n">url</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC415'>        <span class="k">pass</span>&#x000A;</div><div class='line' id='LC416'>&#x000A;</div><div class='line' id='LC417'>    <span class="k">def</span> <span class="nf">manualVideoCheck</span><span class="p">(</span><span class="bp">self</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC418'>        <span class="k">pass</span>&#x000A;</div><div class='line' id='LC419'>&#x000A;</div><div class='line' id='LC420'>    <span class="k">def</span> <span class="nf">localProxy</span><span class="p">(</span><span class="bp">self</span><span class="p">,</span> <span class="n">param</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC421'>        <span class="k">pass</span>&#x000A;</div><div class='line' id='LC422'>&#x000A;</div><div class='line' id='LC423'>    <span class="k">def</span> <span class="nf">destroy</span><span class="p">(</span><span class="bp">self</span><span class="p">):</span>&#x000A;</div><div class='line' id='LC424'>        <span class="k">pass</span>&#x000A;</div></pre><div class="markdown-code-block-copy-btn"></div></div></div>
</div>
<script>
  window.Gitee.initReadmeCatalog();
  toMathMlCode('','markdown-body');
  $('.file_content a, .catalog-li a.anchor').click(function () {
    var anchor = $(this).attr('href')
    window.location.hash = anchor
  })
</script>

<div class='tree_progress'>
<div class='ui active inverted dimmer'>
<div class='ui small text loader'>Loading...</div>
</div>
</div>
</div>
</div>
<div class='ui small modal' id='modal-linejump'>
<div class='ui custom form content'>
<div class='field'>
<div class='ui right action input'>
<input placeholder='跳转至某一行...' type='number'>
<div class='ui orange button'>
跳转
</div>
</div>
</div>
</div>
</div>
<script>
  $(function() {
    var $fileTitle = $('.file_title');
    var $fixedDiv = $('.file_breadcrumb_wrapper');
    function checkFileTitleTop() {
      if (!$fileTitle.length) return;
      var rect = $fileTitle[0].getBoundingClientRect();
      if (rect.top <= 46) {
        $fixedDiv.show();
        var $fileCatalog = $('.file_catalog')
        if($fileCatalog.length){
          const h = Math.ceil($fileTitle.height())
          $fileCatalog.css('top', `${46+h}px`);
        }
  
      } else {
        $fixedDiv.hide();
      }
    }
    $(window).on('scroll', window.globalUtils.throttle(checkFileTitleTop,100));
    checkFileTitleTop();
  });
</script>

<div class='complaint'>
<div class='ui modal small form' id='landing-comments-complaint-modal'>
<i class='iconfont icon-close close'></i>
<div class='header'>
举报
</div>
<div class='content'>
<div class='appeal-success-tip hide'>
<i class='iconfont icon-ic_msg_success'></i>
<div class='appeal-success-text'>
举报成功
</div>
<span>
我们将于2个工作日内通过站内信反馈结果给你！
</span>
</div>
<div class='appeal-tip'>
请认真填写举报原因，尽可能描述详细。
</div>
<div class='ui form appeal-form'>
<div class='inline field'>
<label class='left-part appeal-type-wrap'>
举报类型
</label>
<div class='ui dropdown selection' id='appeal-comments-types'>
<div class='text default'>
请选择举报类型
</div>
<i class='dropdown icon'></i>
<div class='menu'></div>
</div>
</div>
<div class='inline field'>
<label class='left-part'>
举报原因
</label>
<textarea class='appeal-reason' id='appeal-comment-reason' name='msg' placeholder='请说明举报原因' rows='3'></textarea>
</div>
<div class='ui message callback-msg hide'></div>
<div class='ui small error text message exceeded-size-tip'></div>
</div>
</div>
<div class='actions'>
<div class='ui button blank cancel'>
取消
</div>
<div class='ui orange icon button disabled ok' id='complaint-comment-confirm'>
发送
</div>
</div>
</div>
<script>
  var $complaintCommentsModal = $('#landing-comments-complaint-modal'),
      $complainCommentType = $complaintCommentsModal.find('#appeal-comments-types'),
      $complaintModalTip = $complaintCommentsModal.find('.callback-msg'),
      $complaintCommentsContent = $complaintCommentsModal.find('.appeal-reason'),
      $complaintCommentBtn = $complaintCommentsModal.find('#complaint-comment-confirm'),
      complaintSending = false,
      initedCommentsType = false;
  
  function initCommentsTypeList() {
    if (!initedCommentsType) {
      $.ajax({
        url: "/appeals/fetch_types",
        method: 'get',
        data: {'type': 'comment'},
        success: function (data) {
          var result = '';
          for (var i = 0; i < data.length; i++) {
            result = result + "<div class='item' data-value='" + data[i].id + "'>" + data[i].name + "</div>";
          }
          $complainCommentType.find('.menu').html(result);
        }
      });
      $complainCommentType.dropdown({showOnFocus: false});
      initedCommentsType = true;
    }
  }
  $complainCommentType.on('click', function() {
    $complaintCommentsModal.modal({
      autofocus: false,
      onApprove: function() {
        return false;
      },
      onHidden: function() {
        restoreCommonentDefault();
      }
    }).modal('show');
  });
  
  $complaintCommentsContent.on('change keyup', function(e) {
    var content = $(this).val();
    if ($.trim(content).length > 0 && $complainCommentType.dropdown('get value').length > 0 ) {
      $complaintCommentBtn.removeClass('disabled');
      return;
    }
    $complaintCommentBtn.addClass('disabled');
  });
  
  
  $complainCommentType.dropdown({
    showOnFocus: false,
    onChange: function(value, text, $selectedItem) {
      if (value.length > 0 && $.trim($complaintCommentsContent.val()).length > 0) {
        $complaintCommentBtn.removeClass('disabled');
        return
      }
      $complaintCommentBtn.addClass('disabled');
    }
  });
  
  function restoreCommonentDefault() {
    $complainCommentType.dropdown('restore defaults');
    $complaintCommentsContent.val('');
    $('.exceeded-size-tip').text('').hide();
    $complaintModalTip.text('').hide();
    setTimeout(function() {
      setCommentSendTip(false);
    }, 1500);
  }
  
  $complaintCommentBtn.on('click',function(e){
    var reason = $complaintCommentsContent.val();
    var appealableId = $('#landing-comments-complaint-modal').attr('data-id');
    if (complaintSending) {
      return;
    }
    var appealType = $complainCommentType.dropdown('get value');
    var formData = new FormData();
    formData.append('appeal_type_id', appealType);
    formData.append('reason', reason);
    formData.append('appeal_type','Note');
    formData.append('target_id',appealableId);
    $.ajax({
      type: 'POST',
      url: "/appeals",
      cache: false,
      contentType: false,
      processData: false,
      data: formData,
      beforeSend: function() {
        setCommentSendStatus(true);
      },
      success: function(res) {
        if (res.status == 200) {
          setCommentSendTip(true);
          setTimeout(function() {
            $complaintCommentsModal.modal('hide');
            restoreCommonentDefault();
          }, 3000);
        }
        setCommentSendStatus(false);
      },
      error: function(err) {
        showCommonTips(err.responseJSON.message, 'error');
        setCommentSendStatus(false);
      }
    })
  });
  
  function showCommonTips(text, type) {
    $complaintModalTip.text(text).show();
    if (type == 'error') {
      $complaintModalTip.removeClass('success').addClass('error');
    } else {
      $complaintModalTip.removeClass('error').addClass('success');
    }
  }
  
  function setCommentSendStatus(value) {
    complaintSending = value;
    if (complaintSending) {
      $complaintCommentBtn.addClass('loading');
      $complaintCommentsContent.attr('readonly', true);
      $complainCommentType.attr('readonly', true);
    } else {
      $complaintCommentBtn.removeClass('loading');
      $complaintCommentsContent.attr('readonly', false);
      $complainCommentType.attr('readonly', false);
    }
  }
  
  function setCommentSendTip(value) {
    if (value) {
      $('.appeal-success-tip').removeClass('hide');
      $('.appeal-tip').addClass('hide');
      $('.appeal-form').addClass('hide');
      $('#landing-comments-complaint-modal .actions').addClass('hide');
    } else {
      $('.appeal-success-tip').addClass('hide');
      $('.appeal-tip').removeClass('hide');
      $('.appeal-form').removeClass('hide');
      $('#landing-comments-complaint-modal .actions').removeClass('hide');
    }
  }
</script>

<div class='ui small modal' id='misjudgment_appeal_modal'>
<i class='close icon'></i>
<div class='header dividing ui'>
误判申诉
</div>
<div class='content'>
<p>此处可能存在不合适展示的内容，页面不予展示。您可通过相关编辑功能自查并修改。</p>
<p>如您确认内容无涉及 不当用语 / 纯广告导流 / 暴力 / 低俗色情 / 侵权 / 盗版 / 虚假 / 无价值内容或违法国家有关法律法规的内容，可点击提交进行申诉，我们将尽快为您处理。</p>
<div class='buttons'>
<div class='ui button blank cancel'>取消</div>
<div class='ui button orange submit'>提交</div>
</div>
</div>
</div>
<style>
  #misjudgment_appeal_modal .buttons {
    float: right;
    margin-top: 30px;
    margin-bottom: 20px; }
    #misjudgment_appeal_modal .buttons .cancel {
      margin-right: 20px; }
</style>
<script>
  var $misjudgmentAppealModal = $('#misjudgment_appeal_modal');
  $('.cancel').on('click',function(){
    $misjudgmentAppealModal.modal('hide');
  });
  var $jsSubmitAppeal = $misjudgmentAppealModal.find('.submit')
  $jsSubmitAppeal.on('click', function(e) {
    e.preventDefault();
    $(this).addClass('loading').addClass('disabled');
    var type = $(this).attr('data-type');
    var id = $(this).attr('data-id');
    var projectId = $(this).attr('data-project-id');
    var appealType = $(this).attr('data-appeal-type');
    $.ajax({
      type: "PUT",
      url: "/misjudgment_appeal",
      data: {
        type: type,
        id: id,
        project_id: projectId,
        appeal_type: appealType
      },
      success: function(data) {
        Flash.info('提交成功');
        $jsSubmitAppeal.removeClass('loading');
        $misjudgmentAppealModal.modal('hide');
        location.reload()
      },
      error: function(e) {
        Flash.error('提交失败:'+e.responseText);
        $jsSubmitAppeal.removeClass('loading').removeClass('disabled');
        location.reload()
      }
    });
  })
</script>

</div>
<script>
  "use strict";
  $('.js-check-star').checkbox('set unchecked')
</script>

</div>
</div>
</div>
<div class='four wide column' style='display: none;'>
<div class='project__right-side'>
<div class='side-item intro'>
<div class='header'>
<h4>简介</h4>
</div>
<div class='content'>
<span class='git-project-desc-text'>自用</span>
<a class='hide spread' href='javascript:void(0);'>
展开
<i class='caret down icon'></i>
</a>
<a class='retract hide' href='javascript:void(0);'>
收起
<i class='caret up icon'></i>
</a>
<div class='intro-list'>
<div class='blank d-flex d-flex-between dropdown item js-project-label_show label-list-line-feed project-label-list ui' data-labels='[]' data-url='/gztzdy/01/update_description'>
<div class='mixed-label'>
</div>

<div class='default'>暂无标签</div>
</div>
<div class='hide item'>
<i class='iconfont icon-link'></i>
<span class='git-project-homepage'>
<a rel="nofollow" id="homepage" target="_blank" href="/gztzdy/01/blob/d/live/py/yangshipin.py">/gztzdy/01/blob/d/live/py/yangshipin.py</a>
</span>
</div>
<!-- - page = @project.page -->
<!-- - if page&.status? -->
<!-- .item -->
<!-- %i.iconfont.icon-giteepage -->
<!-- Pages： -->
<!-- = link_to page.domain_url, page.domain_url, target: '_blank' -->
<div class='item star-item'>
<i class='iconfont icon-star'></i>
<a class="action-social-count " title="0" href="/gztzdy/01/stargazers"><span class='text-bold'>
0
</span>
Stars
</a></div>
<div class='item watch-item'>
<i class='iconfont icon-watch'></i>
<a class="action-social-count" title="1" href="/gztzdy/01/watchers"><span class='text-bold'>
1
</span>
Watching
</a></div>
<div class='item'>
<i class='iconfont icon-fork'></i>
<a class="action-social-count disabled-style" title="0" href="/gztzdy/01/members"><span class='text-bold'>
0
</span>
Forks
</a></div>
</div>
</div>
<div class='content intro-form'>
<div class='ui small input'>
<textarea name='project[description]' placeholder='描述' rows='5'></textarea>
</div>
<div class='ui small input'>
<input data-regex-value='(^$)|(^(http|https):\/\/(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5]).*)|(^(http|https):\/\/[a-zA-Z0-9]+([_\-\.]{1}[a-zA-Z0-9]+)*\.[a-zA-Z]{2,10}(:[0-9]{1,10})?(\?.*)?(\/.*)?$)' name='project[homepage]' placeholder='主页(eg: https://gitee.com)' type='text'>
</div>
<button class='ui orange button mt-1 btn-save'>
保存更改
</button>
<div class='ui blank button btn-cancel-edit'>
取消
</div>
</div>
</div>
<div class='side-item release'>
<div class='header'>
<h4>发行版</h4>
</div>
<div class='content'>
<span class='text-muted'>
暂无发行版
</span>
</div>
</div>
<div class='side-item contrib' data-url='/gztzdy/01/contributors_count?ref=d' id='contributor'>
<div class='header'>
<h4>
贡献者
<span class='text-muted' id='contributor-count'></span>
</h4>
<a class="ui link button pull-right" href="/gztzdy/01/contributors?ref=d">全部</a>
</div>
<div class='content' id='contributor-list'></div>
<div class='ui active centered inline loader' id='contributor-loader'></div>
</div>
<div class='side-item' id='languages'>
<div class='header'>
<h4>
语言
</h4>
</div>
<div class='content'>
<div class='lang-bar-container mb-2'>
<div class='lang-bar'>
<div class='bar' style='width: 100.0%;background:#3572A5'></div>
</div>
</div>
<div class='lang-legend'>
<span class='d-align-center'>
<span class='lang-dot' style='background:#3572A5'></span>
<a class="lang-text" href="/explore/all?lang=Python">Python</a>
<a class="percentage ml-1 text-muted" href="/explore/all?lang=Python">100.0%</a>
</span>
</div>
</div>
</div>

<div class='side-item events' data-url='/gztzdy/01/events.json' id='proj-events'>
<div class='header'>
<h4>近期动态</h4>
</div>
<div class='content'>
<div class='ui comments' id='event-list'></div>
<a class="loadmore hide" href="javascript:void(0);">加载更多
<i class='icon dropdown'></i>
</a><center>
<div class='text-muted nomore hide'>不能加载更多了</div>
<div class='ui inline loader active'></div>
</center>
</div>
</div>
</div>
<div class='ui modal tiny' id='edit-project-description'>
<i class='iconfont icon-close close'></i>
<div class='header'>编辑仓库简介</div>
<div class='content'>
<div class='item mb-2'>
<div class='title label'>简介内容</div>
<div class='ui small input'>
<textarea maxlength='200' name='project[description]' placeholder='描述' rows='5'>自用</textarea>
</div>
</div>
<div class='item mb-2'>
<div class='title label'>主页</div>
<div class='ui small input'>
<input data-regex-value='(^$)|(^(http|https):\/\/(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5]).*)|(^(http|https):\/\/[a-zA-Z0-9]+([_\-\.]{1}[a-zA-Z0-9]+)*\.[a-zA-Z]{2,10}(:[0-9]{1,10})?(\?.*)?(\/.*)?$)' name='project[homepage]' placeholder='主页(eg: https://gitee.com)' type='text'>
</div>
</div>
</div>
<div class='actions'>
<button class='ui button blank cancel'>取消</button>
<button class='ui button orange btn-save'>保存更改</button>
</div>
</div>

<style>
  #readme-name,
  .license-popup {
    color: #005980;
    cursor: pointer; }
  
  .license-clickable {
    color: #005980;
    cursor: pointer;
    -webkit-transition: color 0.2s ease;
    transition: color 0.2s ease; }
</style>
<script>
  // 公共函数：平滑滚动到指定的license标题
  function scrollToLicenseTitle(licenseIndex) {
    var container = $('.file_readme_title')[0];
    
    if (!container) return;
    
    if (licenseIndex === undefined || licenseIndex === null) {
      // 如果没有licenseIndex，滚动到最左侧
      container.scrollTo({
        left: 0,
        behavior: 'smooth'
      });
      return;
    }
    
    var selectedElement = $('#license-title-' + licenseIndex)[0];
    
    if (selectedElement) {
      // 计算目标位置（元素相对于容器的位置）
      var containerRect = container.getBoundingClientRect();
      var elementRect = selectedElement.getBoundingClientRect();
      var scrollLeft = container.scrollLeft;
      var targetScrollLeft = scrollLeft + (elementRect.left - containerRect.left) - 20; // 留20px边距
      
      // 平滑滚动到目标位置
      container.scrollTo({
        left: targetScrollLeft,
        behavior: 'smooth'
      });
    }
  }
  
  function scrollToReadmeBox() {
    var readmeBox = document.getElementById('git-readme');
    if (readmeBox) {
      const topPos = readmeBox.offsetTop;
      window.scrollTo({ top: topPos, behavior: "smooth" });
    }
  }
  
  window.gon.projectRightSide = {
    homepage: null,
    description: "自用",
    url: '/gztzdy/01/update_description',
    i18n: {
      invalidHomepage: '不是有效的 http 地址',
      descriptionLimitExceeded: '简介长度不得超过%{limit}个字符',
      noDescription: '暂无描述',
      noPermission: '无权限操作！',
      requestError: '修改发生错误，请稍后重试！'
    }
  }
  window.gon.cloneArrSelectedLabel = [] || []
  $(function () {
    var $editModal = $('#edit-project-description')
    $editModal.modal({
      onShow: function () {
        window.globalUtils.getFocus($editModal.find('textarea'))
      }
    })
    $('.project__right-side').on('click', '.header .btn-edit', function () {
      $editModal.modal('show')
    })
    $('.license-popup').popup({ position: 'bottom center', lastResort: 'bottom center' })
  
    // 处理每个license的点击事件
    $('.license-clickable').click(function(event) {
      event.preventDefault();
      event.stopPropagation();
      
      var licenseName = $(this).data('license-name');
      var licenseIndex = $(this).data('license-index');
      var licenseFilename = $(this).data('license-filename');
      
      // 如果license文件名是README.md，则跳转到readme tab
      if (licenseFilename === 'README.md') {
        // 显示readme内容区域
        $('.readme-content').show()
        $('.readme-edit').show()
        $('.lisence-content').hide()
        $('.lisence-edit').hide()
        
        // 移除所有license标题的active-title类，然后为readme标题添加active-title类
        $('.file_title_license').removeClass('active-title');
        $('.file_title_readme').addClass('active-title');
        
        // 滚动到最左侧
        scrollToLicenseTitle();
      } else {
        // 显示license内容区域
        $('.lisence-edit').hide()
        $('.readme-content').hide()
        $('.readme-edit').hide()
        
        // 移除所有license标题的active-title类，然后为对应的标题添加active-title类
        $('.file_title_license').removeClass('active-title');
        $('#license-title-' + licenseIndex).addClass('active-title');
        $('.file_title_readme').removeClass('active-title');
        
        // 隐藏所有license内容，然后只显示选中的license内容
        $('.lisence-content').hide()
        $('#license-content-' + licenseIndex).show();
        $('#license-edit-' + licenseIndex).show();
        
        // 平滑滚动到对应的license标题
        scrollToLicenseTitle(licenseIndex);
      }
      
      scrollToReadmeBox()
    });
    
    $(".box-readme").click(function(event) {
      $('.lisence-content').hide()
      $('.lisence-edit').hide()
      $('.readme-content').show()
      $('.readme-edit').show()
      $('.file_title_license').removeClass('active-title')
      $('.file_title_readme').addClass('active-title')
      scrollToLicenseTitle()
      scrollToReadmeBox()
    });
  
    $('.js-project-label_show').projectLabel({
      i18n: {
        empty: "标签名不能为空",
        verify: "标签名只允许包含中文、字母、数字或者中划线(-)，不能以中划线开头，且长度少于35个字符",
        max: "最多选择 5 个标签"
      }
    })
  })
</script>

</div>
<div class='project-right-side-contaner' id='code-parsing'>
<div class='d-flex-between mb-2'>
<div class='title fs-16 d-align-center'>
<img class='mr-1' height='32' src='/static/images/mjc_icon@2x.png' width='32'>
<span class='ai-file-name'>马建仓 AI 助手</span>
</div>
<div>
<i class='iconfont icon-close close gitee-icon-close'></i>
</div>
</div>
<div class='code-parsing-content'>
<div class='sub_title'></div>
<div class='markdown-body'></div>
<div class='bottom-content'>
<div class='js-code-parsing-img'></div>
<div class='ai_code_btns_simple'>
<div class='ai_code_btns_simple_container'>
<div class='mr-1 test-more'>尝试更多</div>
<div class='btn_box' data-content='帮我解读代码' data-text='代码解读' data-value='code_explain'>
<div class='btn_box_title'>代码解读</div>
</div>
<div class='btn_box' data-content='帮我代码找茬' data-text='代码找茬' data-value='code_review'>
<div class='btn_box_title'>代码找茬</div>
</div>
<div class='btn_box' data-content='帮我优化代码' data-text='代码优化' data-value='code_improve'>
<div class='btn_box_title'>代码优化</div>
</div>
</div>
</div>
</div>
</div>
<div class='skeleton'>
<div class='line line1'></div>
<div class='line line2'></div>
<div class='line line3'></div>
<div class='line line4'></div>
<div class='line line1'></div>
<div class='line line2'></div>
<div class='line line3'></div>
<div class='line line4'></div>
<div class='line line1'></div>
<div class='line line2'></div>
<div class='line line3'></div>
<div class='line line4'></div>
</div>
<div class='resize-handle'>
<div class='resize-handle-line'></div>
</div>
<script src="/static/javascripts/markdown-it.min.js"></script>
<script src="https://cn-assets.gitee.com/assets/ai_code_parsing/app-f83eb69e2ecd107b1a533333dea1f4eb.js"></script>
<script>
  $(function() {
    var maxWidthPercentage = 0.5;
    $("#code-parsing").resizable({
      handles: 'e, w', // 通过左边调整大小
      minWidth: 350, // 设置 代码解析框 的最小宽度
      resize: function(event, ui) {
        var parentWidth = $(this).parent().width();
        var newWidthDiv2 = ui.size.width;
        var newWidthDiv1 = parentWidth - newWidthDiv2;
        // 计算最大宽度
        var maxWidthDiv2 = parentWidth * maxWidthPercentage;
        // 确保 代码解析框 不超过最大宽度
        newWidthDiv2 = Math.min(newWidthDiv2, maxWidthDiv2);
        // 确保 文件详情 至少有最小宽度
        newWidthDiv1 = Math.max(parentWidth - newWidthDiv2, 750);
  
        var percentageCode = (newWidthDiv2 / parentWidth) * 100;
        var percentageProject = (newWidthDiv1 / parentWidth) * 100;
  
        $('#code-parsing').css('width',percentageCode+"%")
        $('.git-project-content-wrapper').find('#sixteen').attr('style', 'width: ' + percentageProject + '% !important;');
        $('.right-wrapper').attr('style', 'width: ' + percentageProject + '% !important;');
        $('.project-conter-container').attr('style', 'width: ' + percentageProject + '% !important;');
      }
    });
  })
</script>

</div>
</div>
</div>
<script>
  (function() {
    $(function() {
      Tree.init();
      return TreeCommentActions.init();
    });
  
  }).call(this);
</script>
<script>
  function scrollToReadmeBox() {
    var readmeBox = document.getElementById('git-readme');
    if (readmeBox) {
      const topPos = readmeBox.offsetTop;
      window.scrollTo({ top: topPos, behavior: "smooth" });
    }
  }
  
  $(".box-readme").click(function(event) {
    $('.lisence-content').hide()
    $('.lisence-edit').hide()
    $('.readme-content').show()
    $('.readme-edit').show()
    $('.file_title_license').removeClass('active-title')
    $('.file_title_readme').addClass('active-title')
    scrollToReadmeBox()
  });
  
  // 防止二次挂载
  if (true) {
    window.gon.tree_left_side_loaded = true;
  }
</script>
<link rel="stylesheet" media="all" href="https://cn-assets.gitee.com/assets/markdown_preview-001478f1b12f2725f1b1f76f36b9ce4e.css" />
<script src="https://cn-assets.gitee.com/assets/markdown_preview-efa1eb7480096c6e1a1264d57dbea013.js"></script>
<script src="https://cn-assets.gitee.com/webpacks/markdown_render-d25026194db8e94dd875.bundle.js" defer="defer"></script>

</div>
<script>
  (function() {
    Gitee.modalHelper = new GiteeModalHelper({
      alertText: '提示',
      okText: '确定'
    });
  
  }).call(this);
</script>
<script>
  Tree.initHighlightTheme('white')
</script>


</div>
<div class='gitee-project-extension'>
<div class='extension public'>1</div>
<div class='extension https'>https://gitee.com/gztzdy/01.git</div>
<div class='extension ssh'>git@gitee.com:gztzdy/01.git</div>
<div class='extension namespace'>gztzdy</div>
<div class='extension repo'>01</div>
<div class='extension name'>01</div>
<div class='extension branch'>d</div>
</div>

<script>
  $(function() {
    GitLab.GfmAutoComplete.dataSource = "/gztzdy/01/autocomplete_sources"
    GitLab.GfmAutoComplete.Emoji.assetBase = '/assets/emoji'
    GitLab.GfmAutoComplete.setup();
  });
</script>

<footer id='git-footer-main'>
<div class='ui container'>
<div class='logo-row'>
<a href="https://gitee.com"><img alt='Gitee - 基于 Git 的代码托管和研发协作平台' class='logo-img logo-light' src='/static/images/logo-black.svg?t=158106666'>
<img alt='Gitee - 基于 Git 的代码托管和研发协作平台' class='logo-img logo-dark' src='/static/images/logo-white-next.svg?t=158106666'>
</a></div>
<div class='name-important'>
北京奥密信息技术有限公司版权所有
</div>
<div class='ui two column grid d-flex-center'>
<div class='eight wide column git-footer-left'>
<div class='ui four column grid' id='footer-left'>
<div class='column'>
<div class='ui link list'>
<div class='item'>
<a class="item" href="/all-about-git">Git 大全</a>
</div>
<div class='item'>
<a class="item" rel="nofollow" href="https://help.gitee.com/learn-Git-Branching/">Git 命令学习</a>
</div>
<div class='item'>
<a class="item" rel="nofollow" href="https://copycat.gitee.com/">CopyCat 代码克隆检测</a>
</div>
<div class='item'>
<a class="item" href="/appclient">APP与插件下载</a>
</div>
</div>
</div>
<div class='column'>
<div class='ui link list'>
<div class='item'>
<a class="item" href="/gitee-stars">Gitee 封面人物</a>
</div>
<div class='item'>
<a class="item" href="/gvp">GVP 项目</a>
</div>
<div class='item'>
<a class="item" rel="nofollow" href="https://blog.gitee.com/">Gitee 博客</a>
</div>
<div class='item'>
<a class="item" href="/enterprises#nonprofit-plan">Gitee 公益计划</a>
</div>
<div class='item'>
<a class="item" href="https://gitee.com/features/gitee-go">Gitee 持续集成</a>
</div>
</div>
</div>
<div class='column'>
<div class='ui link list'>
<div class='item'>
<a class="item" href="/api/v5/swagger">OpenAPI</a>
</div>
<div class='item'>
<a class="item" href="https://gitee.com/oschina/mcp-gitee">MCP Server</a>
</div>
<div class='item'>
<a class="item" href="https://help.gitee.com">帮助文档</a>
</div>
<div class='item'>
<a class="item" href="/self_services">在线自助服务</a>
</div>
<div class='item'>
<a class="item" href="/help/articles/4378">更新日志</a>
</div>
</div>
</div>
<div class='column'>
<div class='ui link list'>
<div class='item'>
<a class="item" href="/about_us">关于我们</a>
</div>
<div class='item'>
<a class="item" rel="nofollow" href=" https://gitee.com/oschina/jobs">加入我们</a>
</div>
<div class='item'>
<a class="item" href="/terms">使用条款</a>
</div>
<div class='item'>
<a class="item" href="/oschina/git-osc/issues">意见建议</a>
</div>
<div class='item'>
<a class="item" href="/links.html">合作伙伴</a>
</div>
</div>
</div>
</div>
</div>
<div class='eight wide column right aligned followus git-footer-right'>
<div class='qrcode mr-1'>
<div class='qrcode-box'>
<img alt="技术交流QQ群" src="https://cn-assets.gitee.com/assets/communication_QR-3b8de44bedfd3cf6c52c96b1a05771c6.png" />
</div>
<p class='mt-1 mini_app-text'>技术交流QQ群</p>
</div>
<div class='qrcode'>
<div class='qrcode-box'>
<img alt="微信服务号" class="weixin-qr" src="https://cn-assets.gitee.com/assets/qrcode-weixin-260803-3cfc55f0e5e92feab6cf176e2d5df4b3.jpg" />
</div>
<p class='mt-1 weixin-text'>微信服务号</p>
</div>
<div class='phone-and-qq column'>
<div class='ui list official-support-container'>
<div class='item'></div>
<div class='item mail-and-zhihu'>
<a rel="nofollow" href="mailto:git@oschina.cn"><i class='iconfont icon-msg-mail'></i>
<span id='git-footer-email'>git#oschina.cn</span>
</a></div>
<div class='item tel'>
<a>
<i class='iconfont icon-tel'></i>
<span>企业版在线使用：400-606-0201</span>
</a>
</div>
<div class='item tel'>
<a class='d-flex'>
<i class='iconfont icon-tel mt-05 mr-05'></i>
<span>专业版私有部署：</span>
<div>
赖经理 13058176526
</div>
</a>
</div>
</div>
</div>
</div>
</div>
</div>
<div class='bottombar'>
<div class='ui container'>
<div class='ui d-flex d-flex-between'>
<div class='seven wide column partner d-flex'>
<div class='open-atom d-flex-center'>
<img class="logo-openatom mr-1" alt="开放原子开源基金会" src="https://cn-assets.gitee.com/assets/logo-openatom-new-955174a984c899d2e230d052bdc237cf.svg" />
<a target="_blank" rel="nofollow" href="https://www.openatom.org/">开放原子开源基金会</a>
<div class='sub-title ml-1'>合作代码托管平台</div>
</div>
<div class='report-12377 d-flex-center ml-3'>
<img class="report-12377__logo mr-1" alt="违法和不良信息举报中心" src="https://cn-assets.gitee.com/assets/12377@2x-1aa42ed2d2256f82a61ecf57be1ec244.png" />
<a target="_blank" rel="nofollow" href="https://www.12377.cn">违法和不良信息举报中心</a>
</div>
<div class='copyright ml-3'>
<a rel="nofollow" href="http://beian.miit.gov.cn/">京ICP备2024059488号</a>
</div>
<div class='beian d-flex-center ml-2'>
<img class="report-12377__logo ml-1" alt="京公网安备11011502039387号" src="https://cn-assets.gitee.com/assets/beian-30b2e25c5da148efae50f89073b26816.png" />
<a target="_blank" rel="nofollow" href="https://beian.mps.gov.cn/#/query/webSearch?code=11011502039387">京公网安备11011502039387号</a>
</div>
</div>
<div class='nine wide column right aligned'>
<i class='icon world'></i>
<a href="/language/zh-CN">简 体</a>
/
<a href="/language/zh-TW">繁 體</a>
/
<a href="/language/en">English</a>
</div>
</div>
</div>
</div>
</footer>

<script>
  var officialEmail = $('#git-footer-email').text()
  $('#git-footer-main .icon-popup').popup({ position: 'bottom center' })
  $('#git-footer-email').text(officialEmail.replace('#', '@'))
  window.gon.popover_card_locale = {
    follow:"关注",
    unfollow:"已关注",
    gvp_title: "GVP - Gitee 最有价值开源项目",
    project: "项目",
    org: "开源组织",
    member: "",
    author: "作者",
    user_blocked: "该用户已被屏蔽或已注销",
    net_error: "网络错误",
    unknown_exception: "未知异常"
  }
  window.gon.select_message = {
    placeholder: "请输入个人空间地址或完整的邮箱地址"
  }
</script>
<script src="https://cn-assets.gitee.com/webpacks/popover_card-bfd9ff90603e23ef133f.bundle.js"></script>
<link rel="stylesheet" media="all" href="https://cn-assets.gitee.com/webpacks/css/gitee_nps-ae0dbee40f6ddc72015a.css" />
<script src="https://cn-assets.gitee.com/webpacks/gitee_nps-3da0deab0b59d5e7f7a4.bundle.js"></script>
<script src="https://cn-assets.gitee.com/webpacks/gitee_icons-db24f196ed7cfb3a6136.bundle.js"></script>



<div class='side-toolbar'>
<div class='button toolbar-help'>
<i class='iconfont icon-help'></i>
</div>
<div class='ui popup left center dark'>点此查找更多帮助</div>
<div class='toolbar-help-dialog'>
<div class='toolbar-dialog-header'>
<h3 class='toolbar-dialog-title'>搜索帮助</h3>
<form class="toolbar-help-search-form" action="/help/load_keywords_data" accept-charset="UTF-8" method="get"><input name="utf8" type="hidden" value="&#x2713;" />
<div class='ui icon input fluid toolbar-help-search'>
<input name='keywords' placeholder='请输入产品名称或问题' type='text'>
<i class='icon search'></i>
</div>
</form>

<i class='iconfont icon-close toolbar-dialog-close-icon'></i>
</div>
<div class='toolbar-dialog-content'>
<div class='toolbar-help-hot-search'>
<div class='toolbar-roll'>
<a class="init active" title="Git 命令在线学习" href="https://help.gitee.com/learn-git-branching/?utm_source==gitee-help-widget"><i class='Blue icon icon-command iconfont'></i>
<span>Git 命令在线学习</span>
</a><a class="init " title="如何在 Gitee 导入 GitHub 仓库" href="https://gitee.com/help/articles/4261?utm_source==gitee-help-widget"><i class='icon icon-clipboard iconfont orange'></i>
<span>如何在 Gitee 导入 GitHub 仓库</span>
</a></div>
<div class='toolbar-list'>
<div class='toolbar-list-item'>
<a href="/help/articles/4114">Git 仓库基础操作</a>
</div>
<div class='toolbar-list-item'>
<a href="/help/articles/4166">企业版和社区版功能对比</a>
</div>
<div class='toolbar-list-item'>
<a href="/help/articles/4191">SSH 公钥设置</a>
</div>
<div class='toolbar-list-item'>
<a href="/help/articles/4194">如何处理代码冲突</a>
</div>
<div class='toolbar-list-item'>
<a href="/help/articles/4232">仓库体积过大，如何减小？</a>
</div>
<div class='toolbar-list-item'>
<a href="/help/articles/4279">如何找回被删除的仓库数据</a>
</div>
<div class='toolbar-list-item'>
<a href="/help/articles/4283">Gitee 产品配额说明</a>
</div>
<div class='toolbar-list-item'>
<a href="/help/articles/4284">GitHub仓库快速导入Gitee及同步更新</a>
</div>
<div class='toolbar-list-item'>
<a href="/help/articles/4328">什么是 Release（发行版）</a>
</div>
<div class='toolbar-list-item'>
<a href="/help/articles/4354">将 PHP 项目自动发布到 packagist.org</a>
</div>
</div>
</div>
<div class='toolbar-help-search-reseult'></div>
</div>
</div>
<script>
  var opt = { position: 'left center'};
  var $helpSideToolbar = $('.button.toolbar-help');
  var $toolbarRoll = $('.toolbar-roll');
  
  $(function() {
    if (false) {
      $helpSideToolbar.popup(opt).popup({lastResort:'left center'})
    } else {
      $helpSideToolbar.popup({lastResort:'left center'}).popup('show', opt);
      setTimeout(function() {
        $helpSideToolbar.popup('hide', opt);
      }, 3000);
    }
  
    if ($toolbarRoll.length) {
      setInterval(function() {
        var $nextActiveLink = $toolbarRoll.find('a.active').next();
        if (!$nextActiveLink.length) {
          $nextActiveLink = $toolbarRoll.find('a:first-child');
        }
        $nextActiveLink.attr('class', 'active').siblings().removeClass('active init');
      }, 5000);
    }
  })
</script>

<div class='toolbar-appeal popup button'>
<i class='iconfont icon-report'></i>
</div>
<div class='ui popup dark'>
仓库举报
</div>
<script>
  $('.toolbar-appeal').popup({ position: 'left center' });
</script>

<div class='button gotop popup' id='gotop'>
<i class='iconfont icon-top'></i>
</div>
<div class='ui popup dark'>回到顶部</div>
</div>
<div class='form modal normal-modal tiny ui' id='unlanding-complaint-modal'>
<i class='iconfont icon-close close'></i>
<div class='header'>
登录提示
</div>
<div class='container actions'>
<div class='content'>
该操作需登录 Gitee 帐号，请先登录后再操作。
</div>
<div class='ui orange icon large button ok'>
立即登录
</div>
<div class='ui button blank cancel'>
没有帐号，去注册
</div>
</div>
</div>
<script>
  var $elm = $('.toolbar-appeal');
  
  $elm.on('click', function() {
    var modals = $("#unlanding-complaint-modal.normal-modal");
    if (modals.length > 1) {
      modals.eq(0).modal('show');
    } else {
      modals.modal('show');
    }
  })
  $("#unlanding-complaint-modal.normal-modal").modal({
    onDeny: function() {
      window.location.href = "/signup?from=";
    },
    onApprove: function() {
      window.location.href = "/login?from=";
    }
  })
</script>

<style>
  .side-toolbar .bdsharebuttonbox a {
    font-size: 24px;
    color: white !important;
    opacity: 0.9;
    margin: 6px 6px 0px 6px;
    background-image: none;
    text-indent: 0;
    height: auto;
    width: auto;
  }
</style>
<style>
  #udesk_btn a {
    margin: 0px 20px 167px 0px !important;
  }
</style>
<script>
  (function() {
    $('#project-user-message').popup({
      position: 'left center'
    });
  
  }).call(this);
</script>
<script>
  Gitee.initSideToolbar()
</script>





<script>
  (function() {
    this.__gac = {
      domain: 'www.oschina.net'
    };
  
  }).call(this);
</script>

<script src="https://cn-assets.gitee.com/webpacks/build_status-0282307d33ff78a2a8f2.bundle.js"></script>
<script src="https://cn-assets.gitee.com/webpacks/scan_status-194728acd3e61212dfe7.bundle.js"></script>
<script src="https://cn-assets.gitee.com/webpacks/mermaid_render-6cc4f65d3aef3eb03851.bundle.js"></script>
<script src="https://cn-assets.gitee.com/webpacks/check_runs-dac90373fa1dd8492e27.bundle.js"></script>
</body>
</html>
