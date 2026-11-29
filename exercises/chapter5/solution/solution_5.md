# 解答 5：将100行函数压缩为Skeleton Code

## 原始函数（假设的100行）

```python
def process_order(order_data: dict, user: User, db_session: Session) -> OrderResult:
    """
    处理订单的完整流程：验证、计算价格、创建订单、发送通知。
    
    Args:
        order_data: 订单数据，包含 items, shipping_address, coupon_code
        user: 下单用户
        db_session: 数据库会话
    
    Returns:
        OrderResult: 包含订单详情和状态
    """
    # === 第1部分：参数验证 (15行) ===
    if not order_data:
        raise ValueError("order_data is required")
    if 'items' not in order_data:
        raise ValueError("items is required")
    if not isinstance(order_data['items'], list):
        raise TypeError("items must be a list")
    if len(order_data['items']) == 0:
        raise ValueError("items cannot be empty")
    for i, item in enumerate(order_data['items']):
        if 'product_id' not in item:
            raise ValueError(f"product_id missing in item {i}")
        if 'quantity' not in item:
            raise ValueError(f"quantity missing in item {i}")
        if item['quantity'] <= 0:
            raise ValueError(f"quantity must be positive in item {i}")
        if item['quantity'] > 99:
            raise ValueError(f"quantity exceeds maximum (99) in item {i}")
    # ... 更多验证逻辑
    
    # === 第2部分：查询商品信息 (20行) ===
    product_ids = [item['product_id'] for item in order_data['items']]
    products = db_session.query(Product).filter(
        Product.id.in_(product_ids)
    ).all()
    product_map = {p.id: p for p in products}
    missing = set(product_ids) - set(product_map.keys())
    if missing:
        raise ValueError(f"Products not found: {missing}")
    for item in order_data['items']:
        product = product_map[item['product_id']]
        if not product.is_available:
            raise ValueError(f"Product {product.name} is unavailable")
        if product.stock < item['quantity']:
            raise ValueError(
                f"Insufficient stock for {product.name}: "
                f"requested {item['quantity']}, available {product.stock}"
            )
    # ... 更多库存检查
    
    # === 第3部分：价格计算 (25行) ===
    subtotal = Decimal('0')
    line_items = []
    for item in order_data['items']:
        product = product_map[item['product_id']]
        unit_price = product.current_price
        quantity = item['quantity']
        line_total = unit_price * quantity
        subtotal += line_total
        line_items.append({
            'product_id': product.id,
            'name': product.name,
            'unit_price': unit_price,
            'quantity': quantity,
            'line_total': line_total
        })
    # 应用优惠券
    discount = Decimal('0')
    if 'coupon_code' in order_data and order_data['coupon_code']:
        coupon = db_session.query(Coupon).filter(
            Coupon.code == order_data['coupon_code'],
            Coupon.is_active == True,
            Coupon.expires_at > datetime.utcnow()
        ).first()
        if coupon:
            discount = coupon.calculate_discount(subtotal)
    # 计算税费
    tax_rate = get_tax_rate(order_data.get('shipping_address', {}))
    tax = (subtotal - discount) * tax_rate
    shipping = calculate_shipping(order_data.get('shipping_address', {}), line_items)
    total = subtotal - discount + tax + shipping
    # ... 更多计算逻辑
    
    # === 第4部分：创建订单 (20行) ===
    order = Order(
        user_id=user.id,
        status='pending',
        subtotal=subtotal,
        discount=discount,
        tax=tax,
        shipping=shipping,
        total=total,
        shipping_address=json.dumps(order_data.get('shipping_address', {})),
        created_at=datetime.utcnow()
    )
    db_session.add(order)
    db_session.flush()  # 获取 order.id
    for li in line_items:
        order_item = OrderItem(
            order_id=order.id,
            product_id=li['product_id'],
            name=li['name'],
            unit_price=li['unit_price'],
            quantity=li['quantity'],
            line_total=li['line_total']
        )
        db_session.add(order_item)
    # ... 更多创建逻辑
    
    # === 第5部分：后处理 (20行) ===
    # 扣减库存
    for item in order_data['items']:
        product = product_map[item['product_id']]
        product.stock -= item['quantity']
        db_session.add(product)
    db_session.commit()
    # 发送通知
    send_order_confirmation_email(user.email, order)
    # 记录日志
    log_order_created(order.id, user.id, total)
    return OrderResult(success=True, order=order)
```

## 压缩后的Skeleton Code

```python
def process_order(order_data: dict, user: User, db_session: Session) -> OrderResult:
    """
    处理订单的完整流程：验证 → 计算价格 → 创建订单 → 后处理。
    返回 OrderResult(success, order)
    """
    # ── 参数验证 ──
    # 验证: order_data 非空, items 为非空列表
    # 验证: 每个 item 包含 product_id(str), quantity(int, 1-99)
    # 若验证失败 → raise ValueError

    # ── 商品查询与库存校验 ──
    # 查询: Product.id IN product_ids
    # 校验: 商品存在, is_available=True, stock >= quantity
    # 若校验失败 → raise ValueError

    # ── 价格计算 ──
    # subtotal = Σ (product.current_price × quantity)
    # discount = coupon.calculate_discount(subtotal)  [可选]
    # tax = (subtotal - discount) × get_tax_rate(address)
    # shipping = calculate_shipping(address, line_items)
    # total = subtotal - discount + tax + shipping

    # ── 创建订单 ──
    # INSERT INTO orders (user_id, status='pending', subtotal, discount, 
    #   tax, shipping, total, shipping_address, created_at)
    # INSERT INTO order_items (order_id, product_id, name, 
    #   unit_price, quantity, line_total)
    # 对每个 line_item

    # ── 后处理 ──
    # 扣减库存: product.stock -= quantity
    # commit, 发送确认邮件, 记录日志

    return OrderResult(success=True, order=order)
```

## 压缩后保留了哪些关键信息

| 保留的信息 | 说明 | 为什么保留 |
|-----------|------|-----------|
| **函数签名** | 完整的参数和返回值类型 | 其他代码调用该函数时需要 |
| **处理流程** | 验证→查询→计算→创建→后处理 | 理解整体业务逻辑 |
| **核心业务规则** | 价格计算公式、状态字段 | 业务逻辑的正确性依赖这些 |
| **异常路径** | 各种raise ValueError | 调用者需要知道可能的异常 |
| **数据库操作** | 涉及的表和关键字段 | 理解数据流向 |
| **外部依赖** | get_tax_rate, send_email等 | 理解副作用 |

## 压缩后省略了哪些信息

| 省略的信息 | 说明 | 为什么可以省略 |
|-----------|------|---------------|
| **具体验证代码** | 每个if-raise的完整实现 | AI能根据描述生成验证逻辑 |
| **循环细节** | for循环的具体写法 | 循环结构是技术细节 |
| **变量赋值** | 中间变量的创建 | AI能自行管理中间变量 |
| **错误消息** | 具体的错误提示文本 | 可以从描述中推断 |
| **类型转换** | json.dumps等 | 技术实现细节 |

## Token对比

```
原始函数：~100行 → ~2000 Token
Skeleton：~35行 → ~350 Token
压缩比：约 5.7:1（节省82% Token）
同时保留了所有关键的结构和语义信息
```
