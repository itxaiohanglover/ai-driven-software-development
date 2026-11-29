# 解答 9：设计一个简单的 .cursor/rules 文件

## .cursor/rules 文件的作用

`.cursor/rules` 是Cursor IDE中的项目级规则文件，定义了AI在生成代码时必须遵循的规范。它充当了项目中不变的**Context Anchor**，确保AI输出的代码与项目风格一致。

## 设计示例（TypeScript + React + Next.js 项目）

```yaml
# .cursor/rules
# 项目：DevBlog - 开发者博客系统
# 此文件定义了AI代码生成的核心规则

rules:
  
  # ============================================
  # 一、技术栈约束
  # ============================================
  tech_stack:
    language: "TypeScript 5.x (strict mode)"
    framework: "Next.js 14 (App Router)"
    styling: "Tailwind CSS 3.x"
    orm: "Prisma 5.x"
    validation: "Zod 3.x"
    state_management: "React Context + useReducer"
    testing: "Vitest + React Testing Library"
    
  # ============================================
  # 二、代码风格
  # ============================================
  code_style:
    # 必须使用 TypeScript，禁止使用 any 类型
    typescript:
      - "禁止使用 any 类型"
      - "所有函数参数必须标注类型"
      - "所有公开API的返回值必须标注类型"
      - "使用 interface 而非 type（组件Props除外）"
      - "使用 const 断言和 as const 而非 enum"
    
    # 命名规范
    naming:
      files: "kebab-case (e.g., user-service.ts)"
      components: "PascalCase (e.g., UserProfile.tsx)"
      functions: "camelCase (e.g., getUserById)"
      types: "PascalCase (e.g., User, PostData)"
      constants: "UPPER_SNAKE_CASE (e.g., MAX_PAGE_SIZE)"
      css_classes: "Tailwind utility classes (不自定义CSS类名)"
    
    # 代码格式
    formatting:
      - "使用单引号"
      - "语句末尾不加分号"
      - "缩进使用2个空格"
      - "每行不超过100字符"
      - "文件末尾保留一个空行"

  # ============================================
  # 三、目录结构
  # ============================================
  directory_structure:
    src:
      app: "Next.js App Router 页面路由"
      components:
        ui: "通用UI组件 (Button, Input, Modal等)"
        layout: "布局组件 (Header, Footer, Sidebar等)"
        features: "功能组件 (PostCard, CommentSection等)"
      lib: "工具函数和业务逻辑（无状态）"
      services: "API调用和数据处理（有状态）"
      hooks: "自定义React Hooks"
      types: "TypeScript类型定义"
      store: "React Context定义"
      constants: "常量定义"
    prisma: "数据库Schema和迁移"
    
  # ============================================
  # 四、依赖规范
  # ============================================
  dependencies:
    # 模块导入顺序
    import_order:
      - "1. React/Next.js 核心库"
      - "2. 第三方库"
      - "3. 项目内模块 (@/components, @/lib 等)"
      - "4. 相对路径导入 (./  ../)"
    
    # 路径别名
    path_aliases:
      "@": "src/"
      "@/components": "src/components/"
      "@/lib": "src/lib/"
      "@/types": "src/types/"
    
    # 禁止使用的包（项目已有替代方案）
    banned_packages:
      - "moment.js → 使用 date-fns"
      - "lodash → 使用原生JS方法或单独导入"
      - "axios → 使用 fetch 或 Next.js 内置方法"

  # ============================================
  # 五、组件规范
  # ============================================
  components:
    # 组件结构
    component_structure:
      - "优先使用函数组件 + Hooks"
      - "每个组件一个文件"
      - "Props类型定义在组件文件内（export interface）"
      - "组件内代码顺序：Hooks → 事件处理 → JSX return"
    
    # 服务端/客户端组件
    server_client:
      - "默认使用Server Component"
      - "只有需要交互(useState/useEffect/onClick)才声明为Client Component"
      - "Client Component文件顶部注明 'use client'"
    
    # 错误处理
    error_handling:
      - "使用 Error Boundary 包装可能出错的组件"
      - "异步操作使用 try-catch + error state"
      - "loading.tsx 和 error.tsx 为每个路由提供"

  # ============================================
  # 六、数据与API规范
  # ============================================
  data_api:
    # 数据获取
    data_fetching:
      - "Server Component: 直接使用 Prisma 查询"
      - "Client Component: 使用 API Route + fetch"
      - "所有数据验证使用 Zod Schema"
    
    # API响应格式
    api_response_format:
      success: "{ data: T, message?: string }"
      error: "{ error: { code: string, message: string, details?: any } }"
    
    # 数据库
    database:
      - "所有表必须有 createdAt 和 updatedAt"
      - "软删除使用 deletedAt 字段"
      - "外键关系必须在Schema中明确声明"

  # ============================================
  # 七、安全规范
  # ============================================
  security:
    - "所有用户输入必须用 Zod 验证"
    - "密码使用 bcrypt 哈希"
    - "API路由必须验证用户身份（除了公开路由）"
    - "禁止在前端代码中硬编码密钥/Token"
    - "使用 Next.js 环境变量管理敏感配置"
    - "所有数据库查询使用参数化查询（Prisma自动处理）"

  # ============================================
  # 八、测试规范
  # ============================================
  testing:
    - "工具函数必须写单元测试"
    - "API路由写集成测试"
    - "组件写快照测试 + 交互测试"
    - "测试文件放在 __tests__ 目录或与源文件同级"
    - "测试命名：{filename}.test.ts"

  # ============================================
  # 九、Git规范
  # ============================================
  git:
    commit_format: "Conventional Commits"
    commit_types:
      - "feat: 新功能"
      - "fix: Bug修复"
      - "refactor: 重构"
      - "docs: 文档"
      - "style: 代码格式"
      - "test: 测试"
      - "chore: 构建/工具"
    branch_naming:
      - "feature/xxx"
      - "fix/xxx"
      - "refactor/xxx"
```

## 设计原则总结

| 原则 | 说明 |
|------|------|
| **具体化** | 每一条规则都是可执行的，不是"代码要好"这种模糊表述 |
| **可验证** | 规则可以通过工具自动检查（ESLint、tsc、Prettier） |
| **优先级** | 安全 > 代码规范 > 风格偏好 |
| **理由说明** | 关键规则附加理由，帮助开发者理解（也帮助AI理解上下文） |
| **持续更新** | 规则应随着项目演进和团队经验积累而更新 |
